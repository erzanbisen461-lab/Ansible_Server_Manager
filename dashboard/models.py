from django.db import models


class Server(models.Model):
    STATUS_CHOICES = [
        ("online", "Online"),
        ("offline", "Offline"),
        ("maintenance", "Maintenance"),
    ]

    name = models.CharField(max_length=100)
    host = models.GenericIPAddressField()
    username = models.CharField(max_length=100, default="ubuntu")
    port = models.PositiveIntegerField(default=22)
    operating_system = models.CharField(max_length=100, default="Ubuntu")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="offline")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return f"{self.name} ({self.host})"


class Playbook(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    file_path = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class AutomationTask(models.Model):
    STATUS_CHOICES = [
        ("pending", "Күтуде"),
        ("running", "Орындалуда"),
        ("completed", "Аяқталды"),
        ("failed", "Қате"),
        ("demo", "DEMO режимі"),
    ]

    playbook = models.ForeignKey(
        Playbook, on_delete=models.SET_NULL, null=True, blank=True
    )
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    output = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Task #{self.pk}"
