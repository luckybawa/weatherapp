from abc import ABC, abstractmethod
from models import WeatherResponse


class WeatherProvider(ABC):
    """
    Abstract base class for weather providers.
    Implement this interface to swap in any real or mock weather source.
    """

    @abstractmethod
    def get_weather(self, city: str) -> WeatherResponse:
        """
        Fetch weather data for a given city.

        Args:
            city: The name of the city to retrieve weather for.

        Returns:
            A WeatherResponse object with weather details.

        Raises:
            CityNotFoundError: If the city is not supported or found.
        """
        pass


class CityNotFoundError(Exception):
    """Raised when a city cannot be found by the weather provider."""
    pass
