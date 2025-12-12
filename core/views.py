# En tu archivo views.py
import requests
from django.shortcuts import render

API_KEY = "f185a144d581e8f34f30c1c9cda3cb73"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"


def weather(request):
    data = None
    error_message = None
    city = ""
    if request.method == "POST":
        # Obtener el valor del campo 'city' del formulario
        city = request.POST.get("city")
        if city:
            API_URL = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric&lang=es"
            try:
                response = requests.get(API_URL, timeout=5)
                response.raise_for_status()
                data = response.json()

            except requests.exceptions.Timeout:
                error_message = (
                    "Error: Tiempo de espera agotado al conectar con la API."
                )
            except requests.exceptions.RequestException as e:
                error_message = f"Error al obtener datos de la API: {e}"
    context = {"data": data, "error": error_message}

    return render(request, "core/index.html", context)


def index(request):
    return render(request, "core/hero.html")
