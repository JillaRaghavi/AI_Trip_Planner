import os
import requests
from dotenv import load_dotenv

load_dotenv()

WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")

def get_weather(destination):
    if not destination:
        return "Weather data unavailable"

    params = {
        "access_key": WEATHER_API_KEY,
        "query": destination
    }

    try:
        response = requests.get(
            "http://api.weatherstack.com/current",
            params=params,
            timeout=6
        )
        response.raise_for_status()
    except requests.RequestException:
        return "Weather data unavailable"

    data = response.json()

    # ✅ Defensive checks (VERY IMPORTANT)
    current = data.get("current")
    if not current:
        return "Weather data unavailable"

    descriptions = current.get("weather_descriptions")
    if not descriptions or len(descriptions) == 0:
        return "Weather data unavailable"

    temperature = current.get("temperature")
    if temperature is None:
        return "Weather data unavailable"

    return f"{descriptions[0]}, {temperature}°C"