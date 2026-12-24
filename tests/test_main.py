from fastapi.testclient import TestClient

from homelab_deploy.main import app

client = TestClient(app)


def test_homepage():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Homelab Deploy Controller",
        "status": "running",
    }


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_list_containers(monkeypatch):
    from homelab_deploy import main

    mock_containers = [
        {
            "name": "homelab-demo",
            "status": "running",
            "image": ["homelab-demo:dev"],
        }
    ]

    monkeypatch.setattr(
        main,
        "list_running_containers",
        lambda: mock_containers,
    )

    response = client.get("/containers")

    assert response.status_code == 200
    assert response.json() == mock_containers
