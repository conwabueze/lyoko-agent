import json

from lyoko.core.tracing import tracer

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather of a city, return the temperature",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "The city name. For example: Taipei, Tokyo, New York, etc.",
                    }
                },
                "required": ["city"],
            },
        },
    }
]


@tracer.tool
def get_weather(city: str) -> str:
    return json.dumps({"city": city, "temperature": "25", "condition": "Sunny"})
