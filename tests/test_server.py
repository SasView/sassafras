"""HTTP smoke test: start the server in a thread and exercise each endpoint."""
import json
import threading
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path

import pytest

from sassafras.backend import Session
from sassafras.server import make_handler

EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "sphere_hardsphere.xml"
TOKEN = "test-token"


@pytest.fixture(scope="module")
def base():
    server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(Session(), TOKEN, {"model": None, "messages": []}))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_address[1]}"
    server.shutdown()


def post(base, path, body=None, raw=None, headers=None, token=TOKEN):
    h = {"X-GUI-Token": token, **(headers or {})}
    data = raw if raw is not None else json.dumps(body or {}).encode()
    if raw is None:
        h["Content-Type"] = "application/json"
    req = urllib.request.Request(base + path, data=data, headers=h, method="POST")
    try:
        with urllib.request.urlopen(req) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read())


def test_page_and_state(base):
    html = urllib.request.urlopen(base + "/").read().decode()
    assert TOKEN in html and "/static/app.js" in html
    assert urllib.request.urlopen(base + "/static/app.js").status == 200
    state = json.loads(urllib.request.urlopen(base + "/api/state").read())
    assert state["catalogue"]["form_factors"] and ".xml" in state["extensions"]


def test_default_port_is_reused_and_falls_back_when_taken(monkeypatch, capsys):
    import socket
    from sassafras import server as srv
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
    monkeypatch.setattr(srv, "DEFAULT_PORT", port)
    first = srv.open_server(None, None)
    try:
        assert first.server_address[1] == port
        second = srv.open_server(None, None)
        assert second.server_address[1] != port and "in use" in capsys.readouterr().out
        second.server_close()
        with pytest.raises(SystemExit, match="Cannot use port"):
            srv.open_server(None, port)       # a port asked for by name is never swapped
    finally:
        first.server_close()
    again = srv.open_server(None, None)       # same address, hence same browser storage, next time
    assert again.server_address[1] == port
    again.server_close()


def test_token_required(base):
    status, out = post(base, "/api/evaluate", {}, token="wrong")
    assert status == 403


def test_upload_describe_evaluate_match(base):
    status, out = post(base, "/api/upload", raw=EXAMPLE.read_bytes(), headers={"X-Filename": EXAMPLE.name})
    assert status == 200 and out["added"][0]["n"] == 120
    ds = out["added"][0]["id"]
    status, desc = post(base, "/api/describe", {"model": "sphere", "structure_factor": "hardsphere"})
    assert status == 200
    params = {p["name"]: p["default"] for p in desc["parameters"]}
    status, ev = post(base, "/api/evaluate", {"model": "sphere", "structure_factor": "hardsphere",
                                              "params": params, "dataset": ds, "window": [0.01, None]})
    assert status == 200 and ev["chisq_n"] < 120 and len(ev["residuals"]) == 120
    status, m = post(base, "/api/match", {"model": "sphere", "structure_factor": "hardsphere",
                                         "params": params, "dataset": ds})
    assert status == 200 and m["scale"] > 0
    status, err = post(base, "/api/evaluate", {"model": "nope", "params": {}})
    assert status == 400 and "Unknown" in err["error"]


def test_fit_endpoints(base):
    pytest.importorskip("bumps")
    import time
    state = json.loads(urllib.request.urlopen(base + "/api/state").read())
    assert state["fit"]["available"] and {m["id"] for m in state["fit"]["methods"]} >= {"lm", "dream"}
    status, out = post(base, "/api/upload", raw=EXAMPLE.read_bytes(), headers={"X-Filename": EXAMPLE.name})
    ds = out["added"][0]["id"]
    req = {"model": "sphere", "structure_factor": "hardsphere", "dataset": ds, "method": "lm",
           "params": {"radius": 58, "volfraction": 0.2, "scale": 0.1, "background": 0.01, "sld": 1, "sld_solvent": 6.3},
           "free": {"radius": [10, 200], "scale": [1e-4, 1]}}
    status, job = post(base, "/api/fit/start", req)
    assert status == 200, job
    for _ in range(200):
        status, st = post(base, "/api/fit/status", {"id": job["id"]})
        if st["state"] not in ("starting", "running"):
            break
        time.sleep(0.05)
    assert st["state"] == "done" and set(st["result"]["values"]) == {"radius", "scale"}
    status, err = post(base, "/api/fit/status", {"id": "nope"})
    assert status == 400
