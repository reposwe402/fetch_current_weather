import requests
from config import api_key, base_url

def fetch_weather(city_name):
    """Fetches weather data for a given city name."""
    complete_url = base_url + "appid=" + api_key + "&q=" + city_name
    response = requests.get(complete_url)
    return response.json()

def parse_weather_data(weather_data):
    """Parses the weather data and returns relevant information."""
    if weather_data["cod"] != "404":
        main_data = weather_data["main"]
        weather_info = {
            "temperature": main_data["temp"],
            "pressure": main_data["pressure"],
            "humidity": main_data["humidity"],
            "description": weather_data["weather"][0]["description"]
        }
        return weather_info
    else:
        return None
