
import asyncio
import json

from mcp import Client


async def main():

    # 1. Connect to HTTP MCP Server
    async with Client("http://127.0.0.1:8000/mcp") as client:

        print("Connected to Weather MCP Server!")

        # 2. Discover available tools
        tools = await client.list_tools()

        print("\nAvailable Tools:")
        for tool in tools.tools:
            print("-", tool.name)

        # 3. Call weather tool
        weather = await client.call_tool(
            "get_weather",
            {"city": "Reston"},
        )

        print("\nWeather:")
        if weather.is_error:
            print("Tool error:", weather.content)
        else:
            print(json.dumps(weather.structured_content, indent=2))

        # 4. Call forecast tool
        forecast = await client.call_tool(
            "get_forecast",
            {"city": "Miami", "days": 3},
        )

        print("\nForecast:")
        if forecast.is_error:
            print("Tool error:", forecast.content)
        else:
            print(json.dumps(forecast.structured_content, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
