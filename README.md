# 🌤 Nimbus — Weather Dashboard

A full-stack weather application with a Flask backend and a polished glass-aesthetic frontend.

---

## 📁 Project Structure

```
weather-app/
├── backend/
│   ├── app.py              # Flask server
│   ├── requirements.txt    # Python dependencies
│   └── .env.example        # Environment variable template
└── frontend/
    └── index.html          # Complete frontend (single file)
```

---

## ⚡ Quick Start

### 1. Get a Free API Key
Sign up at **https://openweathermap.org/api** (free tier is fine).
Copy your API key.

### 2. Set Up the Backend

```bash
cd backend

# Install dependencies
pip install -r requirements.txt

# Create your .env file
cp .env.example .env

# Paste your API key into .env
# OPENWEATHER_API_KEY=your_actual_key_here

# Start the server
python app.py
```

Backend runs at `http://localhost:5000`

### 3. Open the Frontend

Simply open `frontend/index.html` in your browser.

> ⚠️ If you get a CORS error, open the file via a local server:
> ```bash
> cd frontend
> python -m http.server 8080
> # Visit http://localhost:8080
> ```

---

## 🔌 API Endpoints

| Endpoint | Params | Description |
|----------|--------|-------------|
| `GET /weather` | `city=bangalore` | Weather by city name |
| `GET /weather` | `lat=12.9&lon=77.5` | Weather by coordinates |
| `GET /forecast` | `city=bangalore` | 5-day forecast |
| `GET /health` | — | Health check |

### Example Response

```json
{
  "location": "Bangalore",
  "country": "IN",
  "temperature": 26.3,
  "feels_like": 27.1,
  "condition": "Clouds",
  "description": "Broken Clouds",
  "humidity": 68,
  "wind_speed": 14.4,
  "pressure": 1012,
  "visibility": 6.0,
  "clouds": 75
}
```

---

## ✨ Features

- 🔍 City name search
- 📍 Auto-detect via geolocation
- 📊 Humidity, wind, visibility, pressure, cloud cover
- 🌅 Sunrise & sunset times
- 📅 5-day forecast
- 🎨 Dynamic theme (changes with weather condition)
- 💾 Remembers last searched city
- ⚡ Error handling for all failure cases

---

## 🔐 Security Note

The API key is stored **only on the backend** in a `.env` file. It is never exposed to the browser. Never commit your `.env` file to version control — add it to `.gitignore`.
