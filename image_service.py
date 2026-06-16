import os
import requests
from dotenv import load_dotenv
from requests.exceptions import RequestException, ReadTimeout

load_dotenv()
SERP_API_KEY = os.getenv("SERP_API_KEY")

IMAGE_CACHE = {}

# if os.getenv("DISABLE_IMAGES") == "1":
#     return None

def get_place_image(place):
    if not place:
        return None

    if place in IMAGE_CACHE:
        return IMAGE_CACHE[place]

    try:
        response = requests.get(
            "https://serpapi.com/search",
            params={
                "engine": "google_images",
                "q": place,
                "api_key": SERP_API_KEY,
                "num": 1
            },
            timeout=6
        )
        response.raise_for_status()

        images = response.json().get("images_results", [])
        if images:
            IMAGE_CACHE[place] = images[0]["original"]
            return IMAGE_CACHE[place]

    except ReadTimeout:
        print(f"[IMAGE TIMEOUT] {place}")

    except RequestException as e:
        print(f"[IMAGE ERROR] {place}: {e}")

    return None