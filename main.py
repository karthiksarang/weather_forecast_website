import requests

city = input("City name: ")

geo = requests.get(
    "https://geocoding-api.open-meteo.com/v1/search",
    params={"name": city, "count": 1},
    timeout=10,
).json()

if "results" not in geo:
    print("City kittiyilla")
else:
    place = geo["results"][0]
    data = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": place["latitude"],
            "longitude": place["longitude"],
            "current": "temperature_2m,wind_speed_10m",
        },
        timeout=10,
    ).json()

    print("Place:", place["name"])
    print("Temperature:", data["current"]["temperature_2m"], "°C")
    print("Wind:", data["current"]["wind_speed_10m"], "km/h")