from pydantic import BaseModel, Field
import json

from lyoko.core.tracing import tracer
from lyoko.tools.registry import registry

class WeatherInput(BaseModel):
    city: str = Field(description="The city name. For example: Taipei, Tokyo, New York, etc.")


@tracer.tool
def get_weather(city: str) -> str:
    """get the weather of a city, return the temperature and condition"""
    return json.dumps({"city": city, "temperature": "25", "condition": "Sunny"})

registry.register(get_weather, WeatherInput)