from django.contrib import admin
from .models import Server, Playbook, AutomationTask

@admin.register(Server)
class ServerAdmin(admin.ModelAdmin):
    list_display = ("name", "host", "username", "port", "operating_system", "status")
    list_filter = ("status", "operating_system")
    search_fields = ("name", "host")

@admin.register(Playbook)
class PlaybookAdmin(admin.ModelAdmin):
    list_display = ("name", "file_path", "created_at")
    search_fields = ("name",)

@admin.register(AutomationTask)
class AutomationTaskAdmin(admin.ModelAdmin):
    list_display = ("id", "playbook", "status", "created_at")
    list_filter = ("status",)
