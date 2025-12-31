import docker
import time

#Connection Docker
client = docker.from_env()

#container busybox
container = client.containers.run(
    "busybox",
    "sleep 3600",
    detach=True
)

print(f"container id: {container.id}")
time.sleep(2)

#Running the command in a container
exe = container.exec_run("hostname")
hostname = exe.output.decode().strip()

print(f"Container hostname: {hostname}")

container.stop()
container.remove()
