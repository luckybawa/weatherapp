from fastapi import Depends, FastAPI, HTTPException, Query

from models import WeatherResponse
from providers import MockWeatherProvider, CityNotFoundError
from providers.base import WeatherProvider

app = FastAPI(
    title="Weather API",
    description="A simple Weather API with a plug-and-play provider design.",
    version="1.0.0",
)

# -----------------------------------------------------------------------
# Dependency: inject the active weather provider here.
# To switch to a real provider, replace MockWeatherProvider() with your
# own implementation of WeatherProvider — no endpoint code needs to change.
# -----------------------------------------------------------------------
def get_weather_provider() -> WeatherProvider:
    return MockWeatherProvider()


@app.get(
    "/weather",
    response_model=WeatherResponse,
    summary="Get weather for a city",
    responses={
        200: {"description": "Successful weather response"},
        404: {"description": "City not found"},
    },
)
def get_weather(
    city: str = Query(..., description="Name of the city"),
    provider: WeatherProvider = Depends(get_weather_provider),
):
    """
    Returns current weather data for the specified city.

    Supported cities (mock provider): **New York**, **London**, **Los Angeles**
    """
    try:
        return provider.get_weather(city)
    except CityNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))


@app.get("/", include_in_schema=False)
def root():
    return {"message": "Weather API is running. Visit /docs for the interactive API docs."}
