import docker


def get_docker_client():
    return docker.from_env()


def list_running_containers():
    client = get_docker_client()
    containers = client.containers.list()

    return [
        {
            "name": container.name,
            "status": container.status,
            "image": container.image.tags,
        }
        for container in containers
    ]
import docker


def get_docker_client():
    return docker.from_env()


def list_running_containers():
    client = get_docker_client()
    containers = client.containers.list()

    return [
        {
            "name": container.name,
            "status": container.status,
            "image": container.image.tags,
        }
        for container in containers
    ]
