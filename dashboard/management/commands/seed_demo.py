from django.core.management.base import BaseCommand
from dashboard.models import Playbook

class Command(BaseCommand):
    help = "Жобаға үш мысал Playbook қосады"

    def handle(self, *args, **options):
        items = [
            ("Ping Servers", "Барлық серверлердің байланысын тексеру", "ansible/playbooks/ping.yml"),
            ("Install Nginx", "Web серверлерге Nginx орнату", "ansible/playbooks/nginx.yml"),
            ("Update Servers", "Debian/Ubuntu пакеттерін жаңарту", "ansible/playbooks/update.yml"),
        ]
        for name, description, path in items:
            Playbook.objects.get_or_create(name=name, defaults={"description": description, "file_path": path})
        self.stdout.write(self.style.SUCCESS("Демо Playbook-тар қосылды."))
