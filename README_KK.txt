ANSIBLE SERVER MANAGER — ІСКЕ ҚОСУ НҰСҚАУЛЫҒЫ

1. ZIP архивті ашыңыз.
2. VS Code арқылы Ansible_Server_Manager папкасын ашыңыз.
3. VS Code Terminal ашыңыз (Terminal → New Terminal).
4. Виртуалды орта жасаңыз:
   python -m venv venv

5. Виртуалды ортаны іске қосыңыз (PowerShell):
   .\venv\Scripts\Activate.ps1

6. Кітапханаларды орнатыңыз:
   python -m pip install -r requirements.txt

7. Деректер базасын дайындаңыз:
   python manage.py makemigrations
   python manage.py migrate

8. Әкімші аккаунтын жасаңыз:
   python manage.py createsuperuser

9. Сайтты іске қосыңыз:
   python manage.py runserver

10. Браузерден ашыңыз:
    http://127.0.0.1:8000/

Әкімші панелі:
http://127.0.0.1:8000/admin/

МАҢЫЗДЫ:
- Бұл жоба Windows-та Django интерфейсін іске қосады.
- Playbook іске қосу әзірше DEMO режимінде ғана орындалады.
- Нақты Ansible/SSH интеграциясы әлі қосылмаған.
- ansible/inventory/hosts.ini ішіндегі IP-адрестер мысал ретінде берілген.
- Нақты серверлерге команда жібермес бұрын SSH кілттері, рұқсаттар,
  қауіпсіз орындау және WSL2/Linux басқару түйіні бөлек бапталуы керек.
