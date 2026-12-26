"""Multi: expression checks, joint BUMPS fit and the IQuana MultiFitter export."""
import importlib.util
import json
import shutil
import subprocess
from pathlib import Path

import numpy as np
import pytest

from sassafras.backend import Session, UserError
from sassafras import multi

bumps = pytest.importorskip("bumps")


@pytest.fixture(scope="module")
def contrast(tmp_path_factory):
    """Three sphere contrasts: shared R = 45 Å, PD 0.1; own scale, background and solvent."""
    from sasmodels.core import load_model
    from sasmodels.data import empty_data1D
    from sasmodels.direct_model import DirectModel
    out = tmp_path_factory.mktemp("contrast")
    q = np.geomspace(0.005, 0.4, 110)
    rng = np.random.default_rng(3)
    calc = DirectModel(empty_data1D(q, resolution=0.05), load_model("sphere"))
    s, ids = Session(), {}
    for name, sld_s, scale, bkg in [("h2o", -0.56, 0.01, 0.05), ("d2o", 6.36, 0.012, 0.02), ("mix", 3.0, 0.011, 0.035)]:
        i = calc(radius=45, radius_pd=0.1, radius_pd_type="schulz", radius_pd_n=35, sld=1.0, sld_solvent=sld_s,
                 scale=scale, background=bkg)
        di = 0.03 * i + 0.002
        f = out / f"{name}.dat"
        np.savetxt(f, np.c_[q, i + rng.normal(0, di), di, 0.05 * q])
        ids[name] = s.load_path(str(f))[0][0].id
    return s, ids


def request(s, ids, **over):
    d = s.describe("sphere", None)
    base = {p["name"]: p["default"] for p in d["parameters"]}
    sld = {"h2o": -0.56, "d2o": 6.36, "mix": 3.0}
    members = [{"id": ids[n], "alias": n, "params": {**base, "radius": 40, "sld": 1.0, "sld_solvent": sld[n],
                                                      "scale": 0.01, "background": 0.03},
                "pd": {"radius": {"width": 0.05, "type": "schulz"}},
                "free": {"radius": [10, 100], "radius_pd": [0, 1], "scale": [1e-4, 1], "background": [0, 0.2]},
                "window": [None, None]} for n in ("h2o", "d2o", "mix")]
    req = {"model": "sphere", "structure_factor": None, "method": "lm", "members": members,
           "shared": ["radius", "radius_pd", "sld"],
           "constraints": {"mix.background": "(h2o.background + d2o.background) / 2"}}
    req.update(over)
    return req


def test_expressions_are_checked():
    known = {"h2o": {"scale", "background"}, "d2o": {"scale", "background"}}
    assert multi.canonical("0.8*scale", "d2o", known) == "0.8 * d2o.scale"
    assert multi.canonical("h2o.scale ^ 2", "d2o", known) == "h2o.scale ** 2"
    for bad in ["__import__('os')", "h2o.scale ** 0.5", "x.scale", "h2o.radius", "abs(h2o.scale)", "h2o.scale if 1 else 2"]:
        with pytest.raises(UserError):
            multi.parse(bad, "d2o", known)


def test_cycles_and_shared_targets_are_refused(contrast):
    s, ids = contrast
    with pytest.raises(UserError, match="Circular"):
        multi.check_request(request(s, ids, constraints={"h2o.scale": "d2o.scale", "d2o.scale": "2 * h2o.scale"}))
    with pytest.raises(UserError, match="shared"):
        multi.check_request(request(s, ids, constraints={"mix.radius": "h2o.radius"}))


def test_joint_fit_recovers_shared_and_per_dataset_values(contrast):
    from sassafras.fit import FitJob
    s, ids = contrast
    job = FitJob(s, request(s, ids))
    assert "mix.background" not in job.labels and "radius" in job.labels
    job.start()
    job.thread.join()
    assert job.state == "done", job.error
    r = job.result
    assert r["multi"] and r["values"]["radius"] == pytest.approx(45, rel=0.02)
    assert r["values"]["radius_pd"] == pytest.approx(0.1, abs=0.02)
    assert r["values"]["d2o.scale"] == pytest.approx(0.012, rel=0.03)
    assert r["chisq_reduced"] == pytest.approx(1, abs=0.3)
    assert r["derived"] == {"mix.background": "(h2o.background + d2o.background) / 2"}


def test_multifitter_notebook(contrast):
    from sassafras.notebook import build
    s, ids = contrast
    out = build(s, {**request(s, ids), "chisq_n": {"h2o": 1.0}})
    src = "\n".join(c["source"] for c in out["notebook"]["cells"])
    assert "fit = MultiFitter()" in src and "fit.add('h2o'" in src
    assert "fit.share('radius', 'radius_pd', 'sld')" in src
    assert "fit.constrain('mix.background', '(h2o.background + d2o.background) / 2')" in src
    assert "result = fit.fit(method='lm')" in src and "fit.save_results(" in src


@pytest.mark.skipif(importlib.util.find_spec("iquana") is None, reason="iquana not installed")
def test_multifitter_notebook_runs_and_matches(contrast, tmp_path, monkeypatch):
    import contextlib
    import io
    from sassafras.notebook import build
    s, ids = contrast
    nb = build(s, request(s, ids))["notebook"]
    monkeypatch.chdir(tmp_path)
    g = {}
    for c in nb["cells"]:
        if c["cell_type"] == "code":
            code = c["source"].replace("fit.plot_model()", "pass").replace("fit.plot_results()", "pass")
            with contextlib.redirect_stdout(io.StringIO()):
                exec(compile(code, "cell", "exec"), g)
    report = str(g["fit"].get_fit_report())
    assert g["result"] is not None and "radius" in report and "derived" in report
    assert (tmp_path / "multi_sphere_h2o_d2o_mix_results").is_dir()


# Both readers of Multi expressions, multi.py (fit, notebook) and multi.js (preview), against one table.
EXPRESSIONS = json.loads(Path(__file__).with_name("expressions.json").read_text())["cases"]
VALUES = {"own": {"x": 3}, "a": {"x": 5, "y": 0.5}}


@pytest.mark.parametrize("text, expected", EXPRESSIONS)
def test_python_reads_the_expression_table(text, expected):
    known = {k: set(v) for k, v in VALUES.items()}
    if expected is None:
        with pytest.raises(UserError):
            multi.parse(text, "own", known)
        return
    tree, _ = multi.parse(text, "own", known)
    assert multi.interpret(tree, lambda a, n: VALUES[a][n]) == pytest.approx(expected)
    again, _ = multi.parse(multi.canonical(text, "own", known), "own", known)     # what the notebook gets
    assert multi.interpret(again, lambda a, n: VALUES[a][n]) == pytest.approx(expected)


@pytest.mark.skipif(shutil.which("node") is None, reason="node not installed")
def test_javascript_reads_the_expression_table():
    source = (Path(multi.__file__).with_name("static") / "multi.js").read_text("utf-8")
    parser = source[source.index("function tokenize("):source.index("function liveExprs(")]
    script = parser + f"""
const values = {json.dumps(VALUES)};
const out = {json.dumps([c[0] for c in EXPRESSIONS])}.map(text => {{
  try {{ return evalExpr(parseExpr(text), 'own', (a, n) => values[a][n]); }} catch {{ return null; }}
}});
console.log(JSON.stringify(out));"""
    run = subprocess.run(["node", "-e", script], capture_output=True, text=True, timeout=60)
    assert run.returncode == 0, run.stderr
    got = json.loads(run.stdout)
    wrong = [(t, want, g) for (t, want), g in zip(EXPRESSIONS, got)
             if (g is None) != (want is None) or (want is not None and g != pytest.approx(want))]
    assert not wrong


@pytest.mark.parametrize("text", ["1 / (x - 3)", "(x - 3) ^ -1"])
def test_interpret_division_by_zero_raises_user_error(text):
    known = {k: set(v) for k, v in VALUES.items()}
    tree, _ = multi.parse(text, "own", known)
    with pytest.raises(UserError, match="Division by zero"):
        multi.interpret(tree, lambda a, n: VALUES[a][n])


@pytest.mark.skipif(shutil.which("node") is None, reason="node not installed")
def test_javascript_multi_free_count_and_summary_html():
    source = (Path(multi.__file__).with_name("static") / "multi.js").read_text("utf-8")
    script = """
const $ = id => ({ dataset: { version: '0.7.0' }, value: 'lm', textContent: '', checked: true, disabled: false, title: '' });
const fullName = () => 'core_shell_sphere';
const fmt = (v, n) => Number(v).toPrecision(n || 4).replace(/\\.?0+$/, '');
const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const fitCurrent = () => true;
const fitNow = () => ({ engine: 'bumps 1.0', method: 'LM', chisq_reduced: 0.8364, n_points: 270, dof: 262, at_bound: [], cancelled: false });
const activeFree = () => ['scale', 'radius', 'radius_pd', 'thickness', 'sld_core', 'sld_shell', 'background'];
const S = {
  activeId: 'd3',
  datasets: [{ id: 'd1', label: 'cm50.xml' }, { id: 'd2', label: 'd2o.xml' }, { id: 'd3', label: 'h2o.xml' }],
  desc: { parameters: [
    { name: 'scale', kind: 'float' }, { name: 'background', kind: 'float' },
    { name: 'radius', kind: 'float', polydisperse: true }, { name: 'thickness', kind: 'float' },
    { name: 'sld_core', kind: 'float' }, { name: 'sld_shell', kind: 'float' },
  ] },
};
const snap = bg => ({
  params: { scale: 0.01, background: bg, radius: 30, thickness: 12, sld_core: 1, sld_shell: 4 },
  pd: { radius: { width: 0.08, type: 'lognormal' } },
  ranges: { scale: { lo: 0, hi: 1 }, background: { lo: 0, hi: 1 }, radius: { lo: 1, hi: 100 },
            thickness: { lo: 1, hi: 50 }, sld_core: { lo: -1, hi: 7 }, sld_shell: { lo: -1, hi: 7 } },
});
const M = {
  enabled: true,
  mode: { core_shell_sphere: { scale: 'all', background: 'each', radius: 'all', thickness: 'all', sld_core: 'all', sld_shell: 'all' } },
  snap: { d1: snap(0.28), d2: snap(0.05), d3: snap(0.51) },
  expr: { d3: { background: '2 * cm50.background - d2o.background' } },
  errors: {},
};
const F = { result: { raw: { stderr: { radius: 0.1, radius_pd: 0.002, 'cm50.background': 0.003 } } } };
const multiOn = () => true;
const multiMembers = () => ['d1', 'd2', 'd3'];
const aliases = () => ({ d1: 'cm50', d2: 'd2o', d3: 'h2o' });
const modeOf = n => M.mode.core_shell_sphere[n] || 'all';
const ensureSnaps = () => {};
const resolveAll = () => {};
const multiTotals = () => null;
let summaryText = () => '', summaryHtml = () => '';
""" + source[source.index("function multiFreeCount("):source.index("const _fitRequest =")] \
      + source[source.index("function multiHeaderLines("):source.index("const _paramsDoc =")] + """
console.log(JSON.stringify({ free: multiFreeCount(), html: summaryHtml() }));
"""
    run = subprocess.run(["node", "-e", script], capture_output=True, text=True, timeout=60)
    assert run.returncode == 0, run.stderr
    out = json.loads(run.stdout)
    assert out["free"] == 8
    assert out["html"].count("<table") == 1
    assert "<pre" not in out["html"]
    assert "PD 0.08 lognormal ± 0.002" in out["html"]
