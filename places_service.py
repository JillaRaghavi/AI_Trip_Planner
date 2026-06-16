import os
import requests
from dotenv import load_dotenv



load_dotenv()

SERP_API_KEY = os.getenv("SERP_API_KEY")

def get_places(destination):
    params = {
        "engine": "google",
        "q": f"top tourist places in {destination}",
        "api_key": SERP_API_KEY,
        "num": 10
    }

    try:
        response = requests.get(
            "https://serpapi.com/search",
            params=params,
            timeout=8
        )
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"[PLACES ERROR] {e}")
        return []   # ⬅ DO NOT CRASH

    data = response.json()
    places = []

    for result in data.get("organic_results", []):
        title = result.get("title")
        if title:
            places.append(title)

    return places[:8]