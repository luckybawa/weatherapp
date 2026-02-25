# Weather API

A simple Weather API built with **FastAPI**, featuring a plug-and-play provider abstraction so the data source can be swapped without touching endpoint logic.

---

## Project Structure

```
weather_app/
│
├── main.py                  # FastAPI app & endpoint definitions
├── models.py                # Pydantic request/response models
├── providers/
│   ├── __init__.py
│   ├── base.py              # Abstract WeatherProvider + CityNotFoundError
│   └── mock_provider.py     # Mock implementation with fake/random data
├── requirements.txt
└── README.md
```

---

## Getting Started

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the server

```bash
uvicorn main:app --reload
```

The API will be available at: `http://127.0.0.1:8000`

---

## API Usage

### `GET /weather?city={city_name}`

Returns current weather data for the specified city.

**Example requests:**

```
GET http://127.0.0.1:8000/weather?city=New York
GET http://127.0.0.1:8000/weather?city=London
GET http://127.0.0.1:8000/weather?city=Los Angeles
```

**Successful response (200):**

```json
{
  "city": "New York",
  "temperature": 25.3,
  "weather": "Sunny",
  "humidity": 60,
  "wind_speed": 10.4
}
```

**City not found (404):**

```json
{
  "detail": "City 'Tokyo' not found. Supported cities: New York, London, Los Angeles."
}
```

---

## Interactive Docs

FastAPI auto-generates interactive documentation:

- **Swagger UI:** `http://127.0.0.1:8000/docs`
- **ReDoc:** `http://127.0.0.1:8000/redoc`

---

## Swapping the Provider

The endpoint depends on the `WeatherProvider` abstraction (`providers/base.py`), not on the mock implementation. To integrate a real weather API:

1. Create a new file, e.g. `providers/openweather_provider.py`
2. Implement the `WeatherProvider` interface:

```python
from providers.base import WeatherProvider, CityNotFoundError
from models import WeatherResponse

class OpenWeatherProvider(WeatherProvider):
    def get_weather(self, city: str) -> WeatherResponse:
        # call real API here ...
        pass
```

3. In `main.py`, update `get_weather_provider()`:

```python
from providers.openweather_provider import OpenWeatherProvider

def get_weather_provider() -> WeatherProvider:
    return OpenWeatherProvider()
```

That's it — no changes needed anywhere else.

---

## Supported Cities (Mock Provider)

| City          | Conditions                              |
|---------------|-----------------------------------------|
| New York      | Sunny, Cloudy, Partly Cloudy, Rainy     |
| London        | Overcast, Drizzle, Foggy, Rainy         |
| Los Angeles   | Sunny, Clear, Partly Cloudy, Warm       |
