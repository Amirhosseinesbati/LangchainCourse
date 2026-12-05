"""Loopback teaching API, single synthetic tenant, no model/network calls."""
from pathlib import Path
import os
from typing import Annotated, Literal

from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel, ConfigDict, StringConstraints

from .jobs import enqueue, initialize, lookup

TENANT = "course-fixture"


class DraftRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    request_key: Annotated[str, StringConstraints(min_length=1,max_length=64,pattern=r"^[a-z0-9_-]+$")]
    template: Literal["summary", "followup"]


def create_app(path: Path, *, capacity=8):
    app = FastAPI(title="Deploy Agent Service (local lab)")
    initialize(path)

    @app.get("/healthz")
    def health():
        return {"status":"alive"}

    @app.post("/jobs",status_code=202)
    def submit(request: DraftRequest, response: Response):
        status, job = enqueue(path,tenant=TENANT,request_key=request.request_key,
                              template=request.template,capacity=capacity)
        if status == "conflict":
            raise HTTPException(409,"idempotency key already belongs to a different request")
        if status == "full":
            raise HTTPException(429,"queue full",headers={"Retry-After":"1"})
        if status == "existing":
            response.status_code = 200
        return {"id":job,"enqueue":status}

    @app.get("/jobs/{job_id}")
    def job(job_id: int):
        row = lookup(path,tenant=TENANT,job_id=job_id)
        if row is None:
            raise HTTPException(404,"job not found")
        return {"state":row[0],"attempts":row[1],"result":row[2]}

    return app


def app_factory():
    return create_app(Path(os.environ["COURSE_DB"]))
