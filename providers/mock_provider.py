from models import WeatherResponse
from providers.base import WeatherProvider, CityNotFoundError


# Hardcoded deterministic weather data per city
CITY_WEATHER_DATA = {
    "new york": {
        "city": "New York",
        "temperature": 25,
        "weather": "Sunny",
        "humidity": 60,
        "wind_speed": 10,
    },
    "london": {
        "city": "London",
        "temperature": 14,
        "weather": "Overcast",
        "humidity": 72,
        "wind_speed": 12,
    },
    "los angeles": {
        "city": "Los Angeles",
        "temperature": 28,
        "weather": "Clear",
        "humidity": 40,
        "wind_speed": 8,
    },
}


class MockWeatherProvider(WeatherProvider):
    """
    A mock weather provider that returns deterministic data
    for a predefined set of cities. Designed to be swapped out for a real
    provider without changing any endpoint logic.
    """

    def get_weather(self, city: str) -> WeatherResponse:
        key = city.strip().lower()

        if key not in CITY_WEATHER_DATA:
            raise CityNotFoundError(
                f"City '{city}' not found. Supported cities: New York, London, Los Angeles."
            )

        data = CITY_WEATHER_DATA[key]

        return WeatherResponse(
            city=data["city"],
            temperature=data["temperature"],
            weather=data["weather"],
            humidity=data["humidity"],
            wind_speed=data["wind_speed"],
        )
