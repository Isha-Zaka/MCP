
import asyncio
import json

from mcp import Client


async def main():

    # Connect to three independent MCP servers
    async with (
        Client("http://127.0.0.1:8001/mcp") as flights,
        Client("http://127.0.0.1:8002/mcp") as hotels,
        Client("http://127.0.0.1:8000/mcp") as weather,
    ):

        print("Connected to all MCP Servers!")

        # 1. Discover tools from each server
        servers = {
            "Flights": flights,
            "Hotels": hotels,
            "Weather": weather,
        }

        for name, client in servers.items():
            tools = await client.list_tools()

            print(f"\n{name} Server Tools:")
            for tool in tools.tools:
                print("-", tool.name)

        # 2. Search flights
        flight_result = await flights.call_tool(
            "search_flights",
            {
                "origin": "IAD",
                "destination": "MIA",
            },
        )

        # 3. Search hotels
        hotel_result = await hotels.call_tool(
            "search_hotels",
            {
                "city": "Miami",
                "max_price": 200,
            },
        )

        # 4. Check weather
        weather_result = await weather.call_tool(
            "get_weather",
            {"city": "Miami"},
        )

        # 5. Display results
        results = {
            "Flights": flight_result,
            "Hotels": hotel_result,
            "Weather": weather_result,
        }

        for name, result in results.items():
            print(f"\n{name} Results:")

            if result.is_error:
                print("Tool error:", result.content)
            else:
                print(
                    json.dumps(
                        result.structured_content,
                        indent=2,
                    )
                )


if __name__ == "__main__":
    asyncio.run(main())
