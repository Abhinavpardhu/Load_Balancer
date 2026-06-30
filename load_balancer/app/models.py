from django.db import models


class RequestLog(models.Model):
    path = models.CharField(max_length=255)
    method = models.CharField(max_length=10)
    backend_name = models.CharField(max_length=100)
    backend_url = models.URLField(max_length=500)
    status_code = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.method} {self.path} -> {self.backend_name}"
