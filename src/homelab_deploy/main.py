from fastapi import FastAPI

from homelab_deploy.docker_client import list_running_containers

app = FastAPI(title="Homelab Deploy")


@app.get("/")
def index():
    return {
        "message": "Homelab Deploy Controller",
        "status": "running",
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/containers")
def containers():
    return list_running_containers()
