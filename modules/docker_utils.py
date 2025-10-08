import docker
from tabulate import tabulate

client = docker.from_env()

def list_docker_images():
    images = client.images.list()
    table = [[img.id, img.tags] for img in images]
    print(tabulate(table, headers=["Image ID", "Tags"], tablefmt="grid"))

def list_containers():
    containers = client.containers.list(all=True)
    table = [[c.name, c.id, c.status, c.image.tags] for c in containers]
    print(tabulate(table, headers=["Name", "ID", "Status", "Image"], tablefmt="grid"))

def container_details(container_name):
    try:
        container = client.containers.get(container_name)
        print(container.attrs)
    except docker.errors.NotFound:
        print(f"Container {container_name} not found.")
