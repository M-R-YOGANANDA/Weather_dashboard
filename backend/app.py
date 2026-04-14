from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import requests
import os
from dotenv import load_dotenv

mock_weather = {
    "location": "Bangalore",
    "country": "IN",
    "temperature": 28,
    "feels_like": 30,
    "temp_min": 25,
    "temp_max": 31,
    "condition": "Clouds",
    "description": "Broken Clouds",
    "icon": "04d",
    "humidity": 70,
    "wind_speed": 12,
    "wind_deg": 180,
    "pressure": 1012,
    "visibility": 6,
    "clouds": 75,
    "sunrise": 1713060000,
    "sunset": 1713105000,
    "timezone": 19800
}







TEST_MODE = True

load_dotenv()

# ✅ IMPORTANT: connect Flask to your frontend folder
app = Flask(
    __name__,
    static_folder="../frontend",   # points to frontend folder
    static_url_path=""
)

CORS(app)

#API_KEY = os.getenv("OPENWEATHER_API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5"

# ✅ Safety check (good practice)
#if not API_KEY:
 #   raise ValueError("API key not found. Set OPENWEATHER_API_KEY in .env")


def kelvin_to_celsius(k):
    return round(k - 273.15, 1)


def build_weather_response(data):
    return {
        "location": data["name"],
        "country": data["sys"]["country"],
        "temperature": kelvin_to_celsius(data["main"]["temp"]),
        "feels_like": kelvin_to_celsius(data["main"]["feels_like"]),
        "temp_min": kelvin_to_celsius(data["main"]["temp_min"]),
        "temp_max": kelvin_to_celsius(data["main"]["temp_max"]),
        "condition": data["weather"][0]["main"],
        "description": data["weather"][0]["description"].title(),
        "icon": data["weather"][0]["icon"],
        "humidity": data["main"]["humidity"],
        "wind_speed": round(data["wind"]["speed"] * 3.6, 1),
        "wind_deg": data["wind"].get("deg", 0),
        "pressure": data["main"]["pressure"],
        "visibility": round(data.get("visibility", 0) / 1000, 1),
        "clouds": data["clouds"]["all"],
        "sunrise": data["sys"]["sunrise"],
        "sunset": data["sys"]["sunset"],
        "timezone": data["timezone"],
    }


# ✅ HOME ROUTE → serves index.html
@app.route("/")
def home():
    return send_from_directory(app.static_folder, "index.html")


# ✅ WEATHER API
@app.route("/weather", methods=["GET"])
def get_weather():

    if TEST_MODE:
        return jsonify(mock_weather)

    city = request.args.get("city")
    lat = request.args.get("lat")
    lon = request.args.get("lon")

    if not city and not (lat and lon):
        return jsonify({"error": "Provide city or lat/lon"}), 400

    try:
        if city:
            url = f"{BASE_URL}/weather?q={city}&appid={API_KEY}"
        else:
            url = f"{BASE_URL}/weather?lat={lat}&lon={lon}&appid={API_KEY}"

        res = requests.get(url, timeout=10)

        if res.status_code == 404:
            return jsonify({"error": "City not found"}), 404
        if res.status_code == 401:
            return jsonify({"error": "Invalid API key"}), 401
        if res.status_code != 200:
            return jsonify({"error": "Weather service unavailable"}), 503

        return jsonify(build_weather_response(res.json()))

    except Exception as e:
        return jsonify({"error": str(e)}), 500
    


mock_forecast = {
    "forecast": [
        {"date": "2026-04-14", "temp_min": 25, "temp_max": 31, "condition": "Clouds", "description": "Cloudy", "icon": "04d", "humidity": 70},
        {"date": "2026-04-15", "temp_min": 26, "temp_max": 32, "condition": "Rain", "description": "Light Rain", "icon": "10d", "humidity": 80},
        {"date": "2026-04-16", "temp_min": 24, "temp_max": 30, "condition": "Clear", "description": "Sunny", "icon": "01d", "humidity": 60},
        {"date": "2026-04-17", "temp_min": 25, "temp_max": 33, "condition": "Clouds", "description": "Overcast", "icon": "04d", "humidity": 75},
        {"date": "2026-04-18", "temp_min": 26, "temp_max": 34, "condition": "Clear", "description": "Hot", "icon": "01d", "humidity": 55}
    ]
}
# ✅ FORECAST API
@app.route("/forecast", methods=["GET"])
def get_forecast():

    if TEST_MODE:
        return jsonify(mock_forecast)

    city = request.args.get("city")
    lat = request.args.get("lat")
    lon = request.args.get("lon")

    if not city and not (lat and lon):
        return jsonify({"error": "Provide city or lat/lon"}), 400

    try:
        # existing API logic...
        pass

    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ✅ HEALTH CHECK
@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(debug=True, port=5000)


