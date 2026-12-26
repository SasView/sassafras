"""Fitting checks (skipped when bumps is not installed)."""
import time

import numpy as np
import pytest

pytest.importorskip("bumps")

from sassafras.backend import Session, UserError  # noqa: E402
from sassafras.fit import FitManager  # noqa: E402

TRUTH = {"radius": 40.0, "scale": 0.02, "background": 0.05}


@pytest.fixture(scope="module")
def setup():
    session = Session()
    q = np.geomspace(2e-3, 0.4, 150)
    clean = np.array(session.evaluate({"model": "sphere", "params": TRUTH,
                                       "grid": {"qmin": q[0], "qmax": q[-1], "n": q.size}})["theory"])
    rng = np.random.default_rng(1)
    di = 0.02 * clean
    rec = dict(label="synthetic", source="upload:synthetic", q=q, i=clean + di * rng.standard_normal(q.size),
               di=di, dq=None)
    ds = session._add_records([rec])[0]
    return session, FitManager(session), ds


def wait(job, timeout=60):
    t0 = time.time()
    while job.state in ("starting", "running"):
        assert time.time() - t0 < timeout
        time.sleep(0.05)
    return job.status()


def base_request(ds, **kw):
    req = {"model": "sphere", "dataset": ds.id, "method": "lm",
           "params": {"radius": 46, "scale": 0.01, "background": 0.0, "sld": 1, "sld_solvent": 6},
           "free": {"radius": [5, 500], "scale": [1e-5, 1], "background": [0, 1]}}
    req.update(kw)
    return req


@pytest.mark.parametrize("method", ["lm", "amoeba"])
def test_fit_recovers_truth_with_uncertainties(setup, method):
    session, fits, ds = setup
    st = fits.start(base_request(ds, method=method))
    out = wait(fits.get(st["id"]))
    assert out["state"] == "done", out
    res = out["result"]
    for k, v in TRUTH.items():
        assert res["values"][k] == pytest.approx(v, abs=5 * res["stderr"][k])
    assert 0.5 < res["chisq_reduced"] < 2
    assert res["dof"] == 150 - 3


def test_window_limits_points_and_pd_width_is_fittable(setup):
    session, fits, ds = setup
    req = base_request(ds, window=[0.01, 0.2], pd={"radius": {"width": 0.05, "type": "gaussian"}})
    req["free"]["radius_pd"] = [0, 0.5]
    out = wait(fits.get(fits.start(req)["id"]))
    assert out["state"] == "done", out
    assert out["result"]["n_points"] == int(np.sum((ds.q >= 0.01) & (ds.q <= 0.2)))
    assert "radius_pd" in out["result"]["values"]


def test_cancel_stops_a_long_fit(setup):
    session, fits, ds = setup
    st = fits.start(base_request(ds, method="dream"))
    time.sleep(0.3)
    fits.cancel(st["id"])
    out = wait(fits.get(st["id"]))
    assert out["state"] in ("cancelled", "done")


def test_bad_requests_are_reported(setup):
    session, fits, ds = setup
    with pytest.raises(UserError):
        fits.start(base_request(ds, free={}))
    with pytest.raises(UserError):
        fits.start(base_request(ds, free={"radius": [100, 500]}))   # start value outside range
    with pytest.raises(UserError):
        fits.start(base_request(ds, dataset=None))


def _core_shell_series(session, pd):
    """Three simulated contrasts of a core-shell sphere, and a joint fit that frees the PD width."""
    q, rng = np.geomspace(4e-3, 0.4, 90), np.random.default_rng(1)
    truth = {"scale": 0.01, "radius": 45, "thickness": 18, "sld_core": 1.0, "sld_shell": 4.0}
    start = {"scale": 0.01, "radius": 60, "thickness": 10, "sld_core": 1.5, "sld_shell": 3.5}
    members = []
    for alias, solvent, bkg in (("h2o", -0.56, 0.08), ("cm50", 2.9, 0.045), ("d2o", 6.35, 0.01)):
        clean = np.array(session.evaluate({
            "model": "core_shell_sphere", "params": {**truth, "sld_solvent": solvent, "background": bkg},
            "pd": {"radius": {"width": 0.1, "type": "gaussian"}},
            "grid": {"qmin": q[0], "qmax": q[-1], "n": q.size}})["theory"])
        di = 0.02 * clean + 0.002
        ds = session._add_records([dict(label=alias, source=f"upload:{alias}", q=q,
                                        i=clean + di * rng.standard_normal(q.size), di=di, dq=None)])[0]
        members.append({"id": ds.id, "alias": alias, "window": [None, None],
                        "params": {**start, "sld_solvent": solvent, "background": bkg},
                        "pd": {"radius": {"width": pd, "type": "gaussian"}},
                        "free": {"scale": [1e-3, 1e3], "radius": [6, 600], "thickness": [1, 100], "sld_core": [-2, 8],
                                 "sld_shell": [-1, 8], "background": [0, 0.2], "radius_pd": [0, 1]}})
    return {"model": "core_shell_sphere", "method": "lm", "members": members,
            "shared": ["scale", "radius", "radius_pd", "thickness", "thickness_pd", "sld_core", "sld_shell"]}


def test_lm_does_not_stall_on_zero_polydispersity():
    session = Session()
    fits = FitManager(session)
    st = fits.start(_core_shell_series(session, pd=0.0))
    res = wait(fits.get(st["id"]))["result"]
    assert res["chisq_reduced"] < 1.5
    assert res["values"]["radius_pd"] == pytest.approx(0.1, abs=0.02)


def test_lm_with_zero_polydispersity_still_finds_a_monodisperse_sample(setup):
    session, fits, ds = setup        # simulated without polydispersity
    req = base_request(ds)
    req["free"]["radius_pd"] = [0, 1]
    res = wait(fits.get(fits.start(req)["id"]))["result"]
    assert res["values"]["radius_pd"] < 0.02
    assert res["values"]["radius"] == pytest.approx(TRUTH["radius"], rel=0.01)
    assert res["chisq_reduced"] < 2


def test_fit_never_returns_something_worse_than_the_start(setup, monkeypatch):
    from bumps import fitters
    session, fits, ds = setup
    monkeypatch.setattr(fitters.FitDriver, "fit", lambda self: (np.array(self.problem.getp()) * 1.5, 0.0))
    req = base_request(ds, params={**TRUTH, "sld": 1, "sld_solvent": 6})
    res = wait(fits.get(fits.start(req)["id"]))["result"]
    assert res["values"] == pytest.approx(TRUTH)
    assert all(e is None for e in res["stderr"].values())
