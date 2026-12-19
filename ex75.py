import os
import django
from django.conf import settings
from django.urls import path
from django.http import HttpResponse
from django.shortcuts import render
from django.core.management import execute_from_command_line

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

settings.configure(
    DEBUG=True,
    SECRET_KEY="clau-secreta",
    ROOT_URLCONF=__name__,
    ALLOWED_HOSTS=["*"],
    MIDDLEWARE=[],
    INSTALLED_APPS=[],
    TEMPLATES=[
        {
            "BACKEND": "django.template.backends.django.DjangoTemplates",
            "DIRS": [],
            "APP_DIRS": True,
            "OPTIONS": {
                "context_processors": [],
            },
        }
    ],
)

def xat(request):
    missatge = request.GET.get("missatge", "")
    resposta = """
    <h1>Webxat</h1>
    <form method="get">
        <input name="missatge" placeholder="Escriu un missatge">
        <button type="submit">Enviar</button>
    </form>
    """
    if missatge:
        resposta += "<p>Missatge: " + missatge.replace("<", "&lt;").replace(">", "&gt;") + "</p>"
    return HttpResponse(resposta)


urlpatterns = [
    path("", xat),
]

if __name__ == "__main__":
    execute_from_command_line(["manage.py", "runserver"])