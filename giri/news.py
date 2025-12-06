# giri/news.py

import requests

API_KEY = "2c52806b981c4bfb86aea1e867bb8561"
BASE_URL = "https://newsapi.org/v2/top-headlines"

def get_news():
    params = {
        "country": "india",  # You can change the country as needed
        "apiKey": API_KEY
    }
    try:
        response = requests.get(BASE_URL, params=params)
        data = response.json()

        if data["status"] != "ok":
            return ["Sorry, I couldn't fetch the news right now."]

        headlines = []
        for article in data["articles"][:5]:  # Get top 5 headlines
            headlines.append(article["title"])
        return headlines

    except Exception as e:
        return ["Sorry, I couldn't fetch the news due to a network error."]


