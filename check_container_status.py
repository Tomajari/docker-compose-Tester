import subprocess
import time

# Run docker-compose up
subprocess.run(["docker-compose", "up", "--build"], capture_output=True, text=True)

# Wait a moment for container to start and possibly crash
time.sleep(2)

# Check status of the container named 'app-1'
result = subprocess.run(
    ["docker", "ps", "-a", "--filter", "name=app-1", "--format", "{{.Status}}"],
    capture_output=True,
    text=True
)

status = result.stdout.strip()
if status.startswith("Exited"):
    print("Container crashed after starting!")
    print(f"Status: {status}")
else:
    print("Container is running or stopped normally.")
    print(f"Status: {status}")
