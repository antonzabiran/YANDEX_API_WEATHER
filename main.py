import requests
from dotenv import load_dotenv
import os


load_dotenv()

def get_weather_forecast(city):
    api_key = os.getenv("YANDEX_WEATHER_API_KEY")
    
    url = "https://api.weather.yandex.ru/v2/forecast"
    
    headers = {
        "X-Yandex-API-Key": api_key
    }

    cities_coords = {
        "Москва": (55.7558, 37.6173),
        "Санкт-Петербург": (59.9343, 30.3351),
        "Гомель": (52.4345, 30.9754),
        "Минск": (53.9000, 27.5590),
        "Киев": (50.4501, 30.5234),
    }

    if city not in cities_coords:
        return f"Город '{city}' не найден в базе. Доступные: {', '.join(cities_coords.keys())}"

    lat, lon = cities_coords[city]

    params = {
        "lat": lat,
        "lon": lon,
        "lang": "ru_RU",
        "limit": 7,         
        "hours": False,      
        "extra": False
    }

    try:
        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()
        data = response.json()

        forecasts = data["forecasts"]
        result = [f"Прогноз погоды для {city}:"]
        
        for forecast in forecasts[:3]:  
            date = forecast["date"]
            day_temp = forecast["parts"]["day"]["temp_avg"]
            night_temp = forecast["parts"]["night"]["temp_avg"]
            condition = forecast["parts"]["day"]["condition"]
            

            conditions_ru = {
                "clear": "ясно",
                "partly-cloudy": "малооблачно",
                "cloudy": "облачно",
                "overcast": "пасмурно",
                "light-rain": "небольшой дождь",
                "rain": "дождь",
                "heavy-rain": "сильный дождь",
                "snow": "снег",
               
            }
            condition_ru = conditions_ru.get(condition, condition)

            result.append(f"{date}: днём {day_temp}°C, ночью {night_temp}°C, {condition_ru}")

        return "\n".join(result)

    except requests.exceptions.RequestException as e:
        return f"Ошибка запроса: {e}"
    except KeyError:
        return "Ошибка обработки ответа от Яндекса (возможно, неверный ключ или лимит)"

print(get_weather_forecast("Гомель"))