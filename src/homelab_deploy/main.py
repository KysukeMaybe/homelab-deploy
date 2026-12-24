from fastapi import FastAPI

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
