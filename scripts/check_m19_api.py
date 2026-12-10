"""Exercise the actual FastAPI ASGI route locally, without binding a socket."""
from pathlib import Path
from tempfile import TemporaryDirectory

from fastapi.testclient import TestClient

from projects.deploy_agent_service.api import create_app
from projects.deploy_agent_service.jobs import process_once


def main():
    with TemporaryDirectory() as work:
        db = Path(work)/"jobs.db"
        with TestClient(create_app(db, capacity=1)) as client:
            assert client.get("/healthz").json() == {"status":"alive"}
            assert client.get("/jobs/999").status_code == 404
            req = {"template":"summary","request_key":"demo"}
            first = client.post("/jobs",json=req)
            assert first.status_code == 202
            job = first.json()["id"]
            assert client.post("/jobs",json=req).status_code == 200
            assert client.post("/jobs",json=req|{"template":"followup"}).status_code == 409
            refused = client.post("/jobs",json=req|{"request_key":"second"})
            assert refused.status_code == 429 and refused.headers["Retry-After"] == "1"
            assert client.post("/jobs",json=req|{"tenant":"unknown"}).status_code == 422
            assert process_once(db) == (job,"done")
            assert client.get(f"/jobs/{job}").json() == {
                "state":"done","attempts":1,"result":"fixture:summary"}
    print("PASS FastAPI health, scoped fixture, validation, replay, conflict, backpressure and worker result")


if __name__ == "__main__":
    main()
