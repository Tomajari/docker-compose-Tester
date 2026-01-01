import subprocess

result = subprocess.run(
    ["docker-compose", "up", "--build"],
    capture_output=True,
    text=True
)

if result.returncode != 0:
    print("docker-compose up failed!")
    print("Error output:")
    print(result.stderr)
else:
    print("docker-compose up succeeded!")
