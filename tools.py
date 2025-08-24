import requests, os
from dotenv import load_dotenv

load_dotenv()

WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")
NEWS_API_KEY = os.getenv("NEWS_API_KEY")

def get_weather(city: str) -> str:
    url = f"http://api.weatherapi.com/v1/current.json?key={WEATHER_API_KEY}&q={city}"
    response = requests.get(url).json()
    return f"{response['location']['name']} Weather: {response['current']['temp_c']}°C, {response['current']['condition']['text']}"

def get_news(topic: str) -> str:
    url = f"https://newsapi.org/v2/everything?q={topic}&apiKey={NEWS_API_KEY}&pageSize=3"
    response = requests.get(url).json()
    headlines = [a['title'] for a in response['articles'][:3]]
    return f"Top News about {topic}:\n- " + "\n- ".join(headlines)
