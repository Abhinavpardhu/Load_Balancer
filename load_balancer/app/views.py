import requests
from django.http import HttpResponse
from django.shortcuts import render
from django.template.defaulttags import register
from django.utils import timezone

from .models import RequestLog

BACKENDS = [
    {"name": "Backend 1", "url": "http://127.0.0.1:8001/"},
    {"name": "Backend 2", "url": "http://127.0.0.1:8002/"},
    {"name": "Backend 3", "url": "http://127.0.0.1:8003/"},
]

next_backend_index = 0
request_counts = {backend["name"]: 0 for backend in BACKENDS}
last_backend_used = "No request yet"


@register.filter
def get_item(dictionary, key):
    return dictionary.get(key)


def get_next_backend():
    global next_backend_index

    backend = BACKENDS[next_backend_index]
    next_backend_index = (next_backend_index + 1) % len(BACKENDS)
    return backend


def proxy_request(request):
    backend = get_next_backend()
    response = requests.get(backend["url"], timeout=2)

    global last_backend_used
    request_counts[backend["name"]] += 1
    last_backend_used = backend["name"]

    RequestLog.objects.create(
        path=request.path,
        method=request.method,
        backend_name=backend["name"],
        backend_url=backend["url"],
        status_code=response.status_code,
        created_at=timezone.now(),
    )

    html = f"""
    <!DOCTYPE html>
    <html lang=\"en\">
    <head>
        <meta charset=\"UTF-8\">
        <title>Load Balancer Response</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 40px; color: #1f2937; }}
            .box {{ background: #f8fafc; border: 1px solid #dbeafe; border-radius: 12px; padding: 20px; max-width: 600px; }}
            .badge {{ display: inline-block; padding: 6px 12px; border-radius: 999px; background: #dbeafe; color: #2563eb; font-weight: bold; margin-bottom: 12px; }}
        </style>
    </head>
    <body>
        <div class=\"box\">
            <div class=\"badge\">Forwarded by Django</div>
            <h1>{response.text}</h1>
            <p>Backend selected: <strong>{backend['name']}</strong></p>
            <p><a href=\"/dashboard/\">Open dashboard</a></p>
        </div>
    </body>
    </html>
    """
    return HttpResponse(html, status=response.status_code)


def dashboard(request):
    context = {
        "backends": BACKENDS,
        "request_counts": request_counts,
        "last_backend_used": last_backend_used,
    }
    return render(request, "app/dashboard.html", context)
