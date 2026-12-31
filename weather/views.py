import os
from pathlib import Path

from django.conf import settings
from django.shortcuts import render
import requests


def _get_env_value(name):
    value = os.getenv(name)
    if value:
        return value
    env_file = Path(settings.BASE_DIR) / ".env"
    if env_file.exists():
        for line in env_file.read_text(encoding="utf-8-sig").splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, val = line.split("=", 1)
                if key.strip() == name:
                    return val.strip().strip('"').strip("'")
    return ""


def index(request):
    weather = None

    if request.method == "POST":
        city = request.POST.get("city", "").strip()
        api_key = _get_env_value("WEATHER_API_KEY")

        if city and api_key:
            url = "https://api.weatherapi.com/v1/current.json"
            response = requests.get(
                url, params={"key": api_key, "q": city}, timeout=10
            )
            data = response.json()

            if "error" not in data:
                weather = {
                    "city": data["location"]["name"],
                    "country": data["location"]["country"],
                    "temperature": data["current"]["temp_c"],
                    "humidity": data["current"]["humidity"],
                    "wind": data["current"]["wind_kph"],
                    "condition": data["current"]["condition"]["text"],
                    "icon": data["current"]["condition"]["icon"],
                }

    return render(request, "index.html", {"weather": weather})
