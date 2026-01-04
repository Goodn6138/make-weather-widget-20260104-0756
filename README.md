# Weather Widget

A simple weather widget built with a Flask backend and a minimal HTML frontend.

## Overview

The application fetches current weather data from the OpenWeatherMap API for a given city and displays it in the browser.

- **Backend** (`app.py`): Flask server exposing a `/weather` endpoint. It uses the `fetch_weather` function (originally from a Tkinter example) to request data from OpenWeatherMap.
- **Frontend** (`index.html`): Simple page with an input field, a button, and a result area. JavaScript calls the backend API and shows the weather information.
- **Configuration**: Replace `YOUR_OPENWEATHERMAP_API_KEY` in `app.py` with a valid API key from OpenWeatherMap.
- **Run**:
  ```bash
  pip install -r requirements.txt
  python app.py
  ```
  Then open `http://127.0.0.1:5000` in a browser.

## Files

- `app.py` – Flask application with the weather‑fetching logic.
- `index.html` – Front‑end UI.
- `requirements.txt` – Python dependencies.
- `README.md` – This documentation.

Make sure to install dependencies and set the API key before using.
