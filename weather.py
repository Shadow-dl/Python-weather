from dotenv import load_dotenv
from pprint import pprint
import requests
import os

load_dotenv()

def get_current_weather(city="patna"):

    request_url =f"http://api.weatherapi.com/v1/current.json?key={os.getenv('API_KEY')}&q={city}"

    weather_data = requests.get(request_url).json()
    return weather_data

if __name__== "__main__":
    print('\n*** Get current weather conditions ***\n')
    city = input("\nPlease enter a city name")
    # check for empty string
    if not bool(city.strip()):
        city = "patna"

    weather_data = get_current_weather(city)
    print("\n")
    pprint(weather_data)