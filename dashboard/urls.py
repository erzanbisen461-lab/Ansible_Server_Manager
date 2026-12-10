from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("servers/", views.servers, name="servers"),
    path("servers/add/", views.add_server, name="add_server"),
    path("servers/<int:pk>/edit/", views.edit_server, name="edit_server"),
    path("servers/<int:pk>/delete/", views.delete_server, name="delete_server"),
    path("monitoring/", views.monitoring, name="monitoring"),
    path("automation/", views.automation, name="automation"),
    path("playbooks/", views.playbooks, name="playbooks"),
    path("inventory/", views.inventory, name="inventory"),
    path("tasks/", views.tasks, name="tasks"),
    path("playbooks/<int:pk>/run/", views.run_playbook, name="run_playbook"),
    path("settings/", views.settings_page, name="settings"),
    path("login/", views.login_page, name="login"),
    path("logout/", views.logout_page, name="logout"),
]
