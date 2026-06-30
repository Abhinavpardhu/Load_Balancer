import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def run(command, cwd):
    print(f"Running: {command} in {cwd}")
    subprocess.run(command, cwd=cwd, shell=True, check=True)


if __name__ == "__main__":
    run("python -m pip install -r requirements.txt", ROOT)
    print("\nBackend servers are ready to be started manually.")
    print("Run the following commands in separate terminals:")
    print("1. cd backend1 && python manage.py runserver 8001")
    print("2. cd backend2 && python manage.py runserver 8002")
    print("3. cd backend3 && python manage.py runserver 8003")
    print("4. cd load_balancer && python manage.py migrate")
    print("5. cd load_balancer && python manage.py createsuperuser")
    print("6. cd load_balancer && python manage.py runserver 8000")
