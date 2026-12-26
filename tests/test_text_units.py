"""Q units of plain-text files: sasdata reads them all as 1/Å, sassafras reads the header."""
import numpy as np
import pytest

from sassafras.backend import Session, text_q_unit


@pytest.fixture(scope="module")
def session():
    return Session()


def write(path, header, qmax=5.0, sep=",", encoding="utf-8"):
    q = np.geomspace(0.05, qmax, 40)
    rows = "\n".join(sep.join(f"{v:.6e}" for v in (a, 1 / a, 0.01 / a, 0.05 * a)) for a in q)
    path.write_bytes(((header + "\n" if header else "") + rows + "\n").encode(encoding))
    return str(path)


@pytest.mark.parametrize("header", [
    "Q (nm^-1),I (cm^-1),dI", "# Q [1/nm]  I [1/cm]", "q_nm-1,I,dI", "Q (nm⁻¹),I", "Q/nm^{-1}, I", '"Q (nm-1)","I"',
    "Q,I,dI,dQ\nnm^-1,cm^-1,cm^-1,nm^-1", "# scattering vector (1/nm), intensity",
    "# converted from Q (1/A)\n# Q (1/nm), I", "sample 3\n12 0.5\nQ (nm^-1),I"])
def test_nm_header_is_converted(session, tmp_path, header):
    added, messages = session.load_path(write(tmp_path / "nm.csv", header))
    ds = added[0]
    assert ds.q.min() == pytest.approx(0.005) and ds.q.max() == pytest.approx(0.5)
    assert ds.dq == pytest.approx(0.05 * ds.q, rel=1e-5)      # dQ is converted too
    assert ds.altered                                        # so notebooks use the converted snapshot
    assert any("converted" in n for n in ds.notes) and any("converted" in m for m in messages)


@pytest.mark.parametrize("header", [
    "Q (1/A),I,dI", "Q (Å⁻¹),I", "Q_invA,I,dI", "# Q (A^-1)", "Q,I,dI\nAng^-1,cm^-1,cm^-1"])
def test_angstrom_header_is_left_alone_without_a_message(session, tmp_path, header):
    added, messages = session.load_path(write(tmp_path / "a.csv", header))
    assert added[0].q.max() == pytest.approx(5.0) and not messages


@pytest.mark.parametrize("header", ["", "Q,I,dI", "# wavelength 0.6 nm, particle size 1 nm", "Q,I\n# thickness (nm)"])
def test_no_q_unit_is_never_converted_but_a_large_q_is_pointed_out(session, tmp_path, header):
    added, messages = session.load_path(write(tmp_path / "large.txt", header, sep=" "))
    assert added[0].q.max() == pytest.approx(5.0)
    assert len(messages) == 1 and "no Q unit" in messages[0]
    added, messages = session.load_path(write(tmp_path / "small.txt", header, qmax=0.5, sep=" "))
    assert added[0].q.max() == pytest.approx(0.5) and not messages


def test_upload_is_converted_and_other_encodings_do_not_fail(session, tmp_path):
    path = write(tmp_path / "nm.dat", "Q (nm^-1)\tI (\u00b5m)", sep="\t", encoding="latin-1")
    added, messages = session.load_bytes("run.dat", open(path, "rb").read())
    assert added[0].q.max() == pytest.approx(0.5) and messages[0].startswith("run.dat")
    assert text_q_unit(path) == "1/nm"


def test_data_without_errors_can_be_modelled_and_matched(session, tmp_path):
    q = np.geomspace(0.005, 0.3, 40)
    curve = session.evaluate({"model": "sphere", "params": {"radius": 40, "scale": 0.02, "background": 0.05},
                              "grid": {"qmin": q[0], "qmax": q[-1], "n": 40}})
    np.savetxt(tmp_path / "two.txt", np.c_[q, curve["theory"]])
    ds = session.load_path(str(tmp_path / "two.txt"))[0][0]
    req = {"model": "sphere", "params": {"radius": 40}, "dataset": ds.id}
    out = session.evaluate(req)
    assert out["chisq"] is None and out["residuals"] is None and None not in out["theory"]
    assert session.match_scale(req)["scale"] == pytest.approx(0.02, rel=1e-3)
