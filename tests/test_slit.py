"""Slit-smeared data, where one slit dimension is often zero (USANS, USAXS)."""
from pathlib import Path

import numpy as np
import pytest

from sassafras.backend import Session, UserError

EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "sphere_slit.xml"
PARAMS = {"radius": 4000, "scale": 0.01, "background": 0.5, "sld": 3.5, "sld_solvent": 6.35}
PD = {"radius": {"width": 0.1, "type": "gaussian"}}


@pytest.fixture(scope="module")
def session():
    return Session()


def add(session, **slit):
    q = np.geomspace(1e-4, 0.05, 60)
    rec = dict(label="slit", source="upload:slit", q=q, i=np.ones_like(q), di=np.ones_like(q),
               **{"dq": None, **{k: None if v is None else np.full_like(q, v) for k, v in slit.items()}})
    return session._add_records([rec])[0]


def theory(session, ds):
    return np.array(session.evaluate({"model": "sphere", "params": {"radius": 500}, "dataset": ds.id})["theory"])


def test_example_loads_as_slit_and_matches_its_model(session):
    ds = session.load_path(str(EXAMPLE))[0][0]
    assert ds.dxl is not None and ds.dxw is None and ds.summary()["resolution"] == "slit"
    out = session.evaluate({"model": "sphere", "params": PARAMS, "pd": PD, "dataset": ds.id})
    assert 0.5 < out["chisq"] < 1.6


@pytest.mark.parametrize("slit", [{"dxl": 0.02}, {"dxl": 0.02, "dxw": 0.002}])
def test_slit_with_or_without_width_smears_the_model(session, slit):
    ds = add(session, **slit)
    assert ds.summary()["resolution"] == "slit"
    data = ds.to_sasmodels_data()
    assert data.dxl is not None and data.dxw is not None      # sasmodels 1.0.7 skips the smearing otherwise
    smeared, plain = theory(session, ds), theory(session, add(session))
    assert np.all(np.isfinite(smeared)) and not np.allclose(smeared, plain, rtol=0.01)


def test_width_without_length_is_explained(session):
    from sassafras.notebook import build
    ds = add(session, dxw=0.002)
    with pytest.raises(UserError, match="no slit length"):       # sasmodels has no such smearing
        theory(session, ds)
    with pytest.raises(UserError, match="no slit length"):
        build(session, {"model": "sphere", "params": {"radius": 500}, "dataset": ds.id})


def test_pinhole_wins_over_slit_as_in_sasmodels(session):
    both, pinhole = add(session, dq=1e-3, dxl=0.02), add(session, dq=1e-3)
    assert both.summary()["resolution"] == "pinhole dQ"
    assert theory(session, both) == pytest.approx(theory(session, pinhole))


def test_slit_data_can_be_fitted(session):
    pytest.importorskip("bumps")
    from sassafras.fit import FitJob
    ds = session.load_path(str(EXAMPLE))[0][0]
    job = FitJob(session, {"model": "sphere", "dataset": ds.id, "method": "lm", "pd": PD,
                           "params": {**PARAMS, "radius": 3600, "scale": 0.012},
                           "free": {"radius": [1000, 9000], "scale": [1e-4, 1], "background": [0, 5]}})
    job._run()
    assert job.state == "done", job.error
    assert job.result["values"]["radius"] == pytest.approx(4000, rel=0.03)


@pytest.mark.parametrize("slit, expected", [({"dxl": 0.02}, "slit_length=0.02)"),
                                            ({"dxl": 0.02, "dxw": 0.002}, "slit_length=0.02, slit_width=0.002)")])
def test_notebook_gets_the_slit(session, slit, expected):
    from sassafras.notebook import build
    ds = add(session, **slit)
    nb = build(session, {"model": "sphere", "params": {"radius": 500}, "dataset": ds.id})["notebook"]
    assert f"set_resolution('slit', {expected}" in "\n".join(c["source"] for c in nb["cells"])
