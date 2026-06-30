from django.contrib import admin
from django.urls import path

from app.views import dashboard, proxy_request

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", proxy_request, name="proxy_request"),
    path("dashboard/", dashboard, name="dashboard"),
]
