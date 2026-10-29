
from mcp.server import MCPServer

mcp = MCPServer("Weather MCP Server")

# Sample data, not live weather
WEATHER_DATA = {
    "reston": {
        "temperature_c": 18,
        "condition": "Cloudy",
        "humidity": 65,
        "forecast": ["Sunny", "Rainy", "Cloudy"],
    },
    "miami": {
        "temperature_c": 29,
        "condition": "Sunny",
        "humidity": 75,
        "forecast": ["Sunny", "Sunny", "Rainy"],
    },
}


@mcp.tool()
def get_weather(city: str) -> dict:
    """Get sample weather information for a city."""

    weather = WEATHER_DATA.get(city.lower())

    if not weather:
        return {"error": "City not found"}

    return {
        "city": city,
        "temperature_c": weather["temperature_c"],
        "condition": weather["condition"],
        "humidity": weather["humidity"],
    }


@mcp.tool()
def get_forecast(city: str, days: int = 2) -> dict:
    """Get a sample weather forecast for a city."""

    weather = WEATHER_DATA.get(city.lower())

    if not weather:
        return {"error": "City not found"}

    if not 1 <= days <= 3:
        return {"error": "Days must be between 1 and 3"}

    return {
        "city": city,
        "forecast": weather["forecast"][:days],
    }


if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        host="127.0.0.1",
        port=8000,
    )
