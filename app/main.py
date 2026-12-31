import os
from fastapi import FastAPI

app = FastAPI(title="GitOps Reference Service")

APP_VERSION = os.getenv("APP_VERSION", "1.0.0")
APP_ENV = os.getenv("APP_ENV", "production")


@app.get("/")
def root() -> dict:
    return {"service": "gitops-reference", "version": APP_VERSION, "env": APP_ENV}


@app.get("/healthz")
def healthz() -> dict:
    return {"status": "ok"}


@app.get("/readyz")
def readyz() -> dict:
    return {"status": "ready"}
