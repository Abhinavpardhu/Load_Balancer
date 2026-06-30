@echo off
REM Run all backend servers and the load balancer in separate windows.

REM Change to the project root directory.
cd /d %~dp0

start "Backend 1" cmd /k "cd /d %~dp0backend1 && python manage.py runserver 8001"
start "Backend 2" cmd /k "cd /d %~dp0backend2 && python manage.py runserver 8002"
start "Backend 3" cmd /k "cd /d %~dp0backend3 && python manage.py runserver 8003"
start "Load Balancer" cmd /k "cd /d %~dp0load_balancer && python manage.py migrate && python manage.py runserver 8000"

echo Started backend servers and load balancer.
echo Open http://127.0.0.1:8000/ for the load balancer.
echo Open http://127.0.0.1:8000/dashboard/ for the dashboard.
pause
