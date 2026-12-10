from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .forms import ServerForm
from .models import Server, Playbook, AutomationTask


@login_required
def dashboard(request):
    total = Server.objects.count()
    online = Server.objects.filter(status="online").count()
    context = {
        "total_servers": total,
        "online_servers": online,
        "offline_servers": Server.objects.filter(status="offline").count(),
        "maintenance_servers": Server.objects.filter(status="maintenance").count(),
        "running_tasks": AutomationTask.objects.filter(status="running").count(),
        "recent_tasks": AutomationTask.objects.select_related("playbook")[:6],
        "online_percent": round(online / total * 100) if total else 0,
    }
    return render(request, "dashboard/dashboard.html", context)


@login_required
def servers(request):
    return render(request, "dashboard/servers.html", {"servers": Server.objects.all()})


@login_required
def add_server(request):
    form = ServerForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Сервер сәтті қосылды.")
        return redirect("servers")
    return render(request, "dashboard/server_form.html", {"form": form, "title": "Жаңа сервер қосу"})


@login_required
def edit_server(request, pk):
    server = get_object_or_404(Server, pk=pk)
    form = ServerForm(request.POST or None, instance=server)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Сервер ақпараты жаңартылды.")
        return redirect("servers")
    return render(request, "dashboard/server_form.html", {"form": form, "title": "Серверді өзгерту"})


@login_required
def delete_server(request, pk):
    server = get_object_or_404(Server, pk=pk)
    if request.method == "POST":
        server.delete()
        messages.success(request, "Сервер жойылды.")
        return redirect("servers")
    return render(request, "dashboard/server_delete.html", {"server": server})


@login_required
def monitoring(request):
    return render(request, "dashboard/monitoring.html", {"servers": Server.objects.all()})


@login_required
def automation(request):
    return render(request, "dashboard/automation.html", {"playbooks": Playbook.objects.all()})


@login_required
def playbooks(request):
    return render(request, "dashboard/playbooks.html", {"playbooks": Playbook.objects.all()})


@login_required
def inventory(request):
    return render(request, "dashboard/inventory.html", {"servers": Server.objects.all()})


@login_required
def tasks(request):
    return render(request, "dashboard/tasks.html", {"tasks": AutomationTask.objects.select_related("playbook")})


@login_required
def run_playbook(request, pk):
    playbook = get_object_or_404(Playbook, pk=pk)
    if request.method == "POST":
        AutomationTask.objects.create(
            playbook=playbook,
            status="demo",
            output=(
                "DEMO: Playbook веб-интерфейстен таңдалды және тапсырма тарихына тіркелді. "
                "Нақты Ansible командасы әлі орындалмайды."
            ),
        )
        messages.info(request, "Тапсырма DEMO режимінде тарихқа тіркелді. Нақты Ansible орындалуы қосылмаған.")
    return redirect("tasks")


@login_required
def settings_page(request):
    return render(request, "dashboard/settings.html")


def login_page(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST.get("username", ""),
            password=request.POST.get("password", ""),
        )
        if user is not None:
            login(request, user)
            return redirect("dashboard")
        messages.error(request, "Логин немесе құпиясөз қате.")
    return render(request, "dashboard/login.html")


@login_required
def logout_page(request):
    if request.method == "POST":
        logout(request)
        return redirect("login")
    return redirect("dashboard")
