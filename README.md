# Django Load Balancer Project

This project is a beginner-friendly Django load balancer built step by step.

## What it demonstrates

- Three simple Django backend servers
- A Django load balancer that forwards requests
- Round Robin request distribution
- A simple dashboard with request counts
- Request logging stored in the database
- Django Admin for viewing logs

## Project structure

- `backend1/` - first backend server
- `backend2/` - second backend server
- `backend3/` - third backend server
- `load_balancer/` - Django load balancer project

## How to run

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Start the three backends in separate terminals:
   ```bash
   cd backend1
   python manage.py runserver 8001
   ```

   ```bash
   cd backend2
   python manage.py runserver 8002
   ```

   ```bash
   cd backend3
   python manage.py runserver 8003
   ```

3. Start the load balancer in its own terminal:
   ```bash
   cd load_balancer
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver 8000
   ```

> Important: Port `8000` must be the load balancer. Ports `8001`, `8002`, `8003` are the backend servers. If you open `http://127.0.0.1:8000/dashboard/` and see a backend 404 page, that means the backend server is running on port `8000` by mistake.

4. Open the app:
   - http://127.0.0.1:8000/
   - http://127.0.0.1:8000/dashboard/
   - http://127.0.0.1:8000/admin/

## Notes

This project intentionally keeps the implementation simple so it is easy to learn from.
