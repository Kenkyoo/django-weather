# Django Weather App

Aplicación simple del clima hecha con **Django**, **HTML**, **Bootstrap** y la API de **OpenWeather**.

---

## 🚀 Demo
**Sitio desplegado:** https://django-weather-b7w1.onrender.com

---

## 📦 Características
- Buscar el clima por ciudad.
- Datos en tiempo real desde OpenWeather.
- Temperatura en grados Celsius.
- Manejo de errores básicos.
- Interfaz simple con Bootstrap.

---

## 🛠 Tecnologías usadas
- Python
- Django 6
- HTML / CSS
- Bootstrap
- Requests (para la API)

---

## 📁 Instalación

1. Clonar el repositorio:
```
git clone https://github.com/Kenkyoo/django-weather
cd django-weather
```

2. Crear entorno virtual:
```
python3 -m venv venv
source venv/bin/activate
```

3. Instalar dependencias:
```
pip install -r requirements.txt
```

4. Ejecutar el servidor:
```
python manage.py runserver
```

---

## 🌦 API
Usa la API gratuita de **OpenWeather**.

```python
API_URL = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric&lang=es"
```

---

## 🚀 Deploy en Render
1. Crear un **Web Service**.
2. Build command:
```
pip install -r requirements.txt
```
3. Start command:
```
gunicorn application.wsgi
```
4. Agregar el dominio de Render a `ALLOWED_HOSTS`.

---

## 📄 Licencia
Código abierto para uso libre.

