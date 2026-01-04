from flask import Flask, request
import requests

# ---------------------------------------------------------------------------
# This file adapts the original Tkinter weather‑widget logic for a Flask backend.
# The core function ``fetch_weather`` is taken directly from the provided snippet.
# ---------------------------------------------------------------------------

API_KEY = "YOUR_OPENWEATHERMAP_API_KEY"  # replace with your key
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def fetch_weather(city: str) -> str:
    """Query OpenWeatherMap for *city* and return a human‑readable string.
    Returns an error message string on failure.
    """
    params = {"q": city, "appid": API_KEY, "units": "metric"}
    try:
        resp = requests.get(BASE_URL, params=params, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        temp = data["main"]["temp"]
        desc = data["weather"][0]["description"].title()
        return f"{city.title()}: {temp:.1f}°C, {desc}"
    except Exception as e:
        return f"Error: {e}"

app = Flask(__name__)

@app.route("/weather")
def weather():
    city = request.args.get("city", "")
    if not city:
        return "Error: No city provided", 400
    result = fetch_weather(city)
    return result

if __name__ == "__main__":
    # Running in debug mode for easy development; switch off in production.
    app.run(debug=True)
