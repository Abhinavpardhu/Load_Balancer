from django.contrib import admin

from .models import RequestLog


@admin.register(RequestLog)
class RequestLogAdmin(admin.ModelAdmin):
    list_display = ("path", "method", "backend_name", "status_code", "created_at")
    list_filter = ("method", "backend_name", "status_code")
    search_fields = ("path", "backend_name")
    ordering = ("-created_at",)
