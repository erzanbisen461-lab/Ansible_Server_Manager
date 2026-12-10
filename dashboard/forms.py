from django import forms
from .models import Server


class ServerForm(forms.ModelForm):
    class Meta:
        model = Server
        fields = ["name", "host", "username", "port", "operating_system", "status"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Web Server 01"}),
            "host": forms.TextInput(attrs={"class": "form-control", "placeholder": "192.168.1.10"}),
            "username": forms.TextInput(attrs={"class": "form-control", "placeholder": "ubuntu"}),
            "port": forms.NumberInput(attrs={"class": "form-control", "min": 1, "max": 65535}),
            "operating_system": forms.TextInput(attrs={"class": "form-control", "placeholder": "Ubuntu 24.04"}),
            "status": forms.Select(attrs={"class": "form-control"}),
        }
