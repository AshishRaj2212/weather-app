from dotenv import load_dotenv
import os
import requests

load_dotenv()

api_key = os.getenv("API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

city = input("Enter the city name: ").strip()

def fetch_weather_api(city):
    
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
        }
    response = requests.get(BASE_URL, params=params, timeout=10)
    response.raise_for_status()
    weather = response.json()
    
    user_city = weather["name"]
    country = weather["sys"]["country"]
    temperature = weather["main"]["temp"]
    feels_like = weather["main"]["feels_like"]
    humidity = weather["main"]["humidity"]
    description = weather["weather"][0]["description"].title()
    wind_speed = weather["wind"]["speed"]
    pressure = weather["main"]["pressure"]

    return {
    "City": user_city,
    "Country": country,
    "Temperature": f"{temperature}°C",
    "Feels Like": f"{feels_like}°C",
    "Humidity": f"{humidity}%",
    "Wind Speed": f"{wind_speed} m/s",
    "Pressure": f"{pressure} hPa",
    "Description": description
}

def main():
    try:
        weather = fetch_weather_api(city)
        print("="*10 + "Weather Report" + "="*10)
        for key, value in weather.items():
            print(f"{key:<15}: {value}")
    except requests.exceptions.HTTPError:
        print("❌ City not found. Please enter a valid city name.")
    except requests.exceptions.Timeout:
        print("⏳ Request timed out. Please try again.")
    except requests.exceptions.RequestException as e:
        print(f"Network Error: {e}")
    except Exception as e:
        print(f"Unexpected Error: {e}")
    print("="*34)

if __name__ == "__main__":
    main()