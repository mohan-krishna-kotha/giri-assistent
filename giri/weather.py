# giri/weather.py

import requests

API_KEY = "8596e0a47e965a01e4fff0502b8178c4"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather(city="banglore"):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }
    try:
        response = requests.get(BASE_URL, params=params)
        data = response.json()

        if data.get("cod") != 200:
            return f"Sorry, I couldn't find weather data for {city}."

        weather = data["weather"][0]["description"].capitalize()
        temp = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        return f"In {city}, it’s {weather} with a temperature of {temp}°C, feels like {feels_like}°C."

    except Exception as e:
        return "Sorry, I couldn't fetch the weather due to a network error."
