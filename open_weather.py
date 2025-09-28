import requests
import openpyxl


response = requests.get("https://api.github.com")
print(response.status_code)

from datetime import datetime
from utils.tools import convert_temp

def fetch_weather():
    city = "Lisbon"
    api_key = "912c622485ebcccfe6e75ebb3dc2de10"
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"

    response = requests.get(url)
    data = response.json()

    weather = {
        "temperature": convert_temp( data.get("main").get("temp"), "c" ),
        "feels_like": convert_temp( data.get("main").get("feels_like"), "c" ),
        "description": data.get("weather")[0].get("description"),
        "wind_speed": data.get("wind").get("speed"),
        "humidity":data.get("main").get("humidity"),
        "place": data.get("name"),
        "timestamp": datetime.now().strftime("%H:%M:%S %d.%m.%Y")
    }


    return weather

fetch_weather()