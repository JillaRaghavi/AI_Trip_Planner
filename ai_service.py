import os
import requests
import json

from weather_service import get_weather
from budget_service import estimate_cost
from image_service import get_place_image
from food_service import get_famous_food


GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"

HEADERS = {
    "Authorization": f"Bearer {os.getenv('GROQ_API_KEY')}",
    "Content-Type": "application/json"
}


# 🔹 Extract valid JSON from AI response
def extract_json_from_ai(text: str) -> str:
    if not text:
        return ""

    text = text.replace("```json", "").replace("```", "").strip()

    start = text.find("{")
    end = text.rfind("}")

    if start == -1 or end == -1 or end <= start:
        return ""

    return text[start:end + 1]


def generate_itinerary(destination, days, budget, interests):

    # 🌦️ Get weather once (city-level)
    weather = get_weather(destination)

    # ================= AI PROMPT =================
    prompt = f"""
Return ONLY valid JSON.
You MUST generate EXACTLY {days} days.

JSON FORMAT:
{{
  "itinerary": [
    {{
      "day": 1,
      "morning": {{
        "place": "",
        "activity": "",
        "crowd": "",
        "description": ""
      }},
      "afternoon": {{
        "place": "",
        "activity": "",
        "crowd": "",
        "description": ""
      }},
      "evening": {{
        "place": "",
        "activity": "",
        "crowd": "",
        "description": ""
      }}
    }}
  ]
}}

Rules:
- Destination: {destination}
- Budget: {budget}
- Weather: {weather}
- Use real places only
- Crowd must be Low / Medium / High
- Description must be 1–2 lines
"""

    def call_ai():
        response = requests.post(
            GROQ_URL,
            headers=HEADERS,
            json={
                "model": "llama-3.1-8b-instant",
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.2
            },
            timeout=25
        )

        if response.status_code != 200:
            raise RuntimeError(response.text)

        return response.json()["choices"][0]["message"]["content"]

    data = None
    raw_content = ""

    # 🔁 Retry AI up to 2 times
    for _ in range(2):
        raw_content = call_ai()
        clean_json = extract_json_from_ai(raw_content)

        if not clean_json:
            continue

        try:
            data = json.loads(clean_json)
            break
        except json.JSONDecodeError:
            continue

    if not data or "itinerary" not in data:
        raise RuntimeError(f"AI returned invalid JSON:\n{raw_content}")

    # ======================================================
    # 🔽 ENRICH EACH PLACE (COST, WEATHER, FOOD, IMAGE)
    # ======================================================
    for day in data["itinerary"]:
        for time in ["morning", "afternoon", "evening"]:
            place_data = day.get(time, {})

            # 💰 Estimated cost
            place_data["estimated_cost"] = estimate_cost(
                budget,
                place_data.get("activity", "")
            )

            # 🌦️ Weather
            place_data["weather"] = weather

            # 🍽️ Famous food
            place_data["food"] = get_famous_food(
                place_data.get("place"),
                destination
            )

            # 🖼️ Place image
            place_data["image"] = get_place_image(
                place_data.get("place")
            )

    return data