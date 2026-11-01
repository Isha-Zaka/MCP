from mcp.server import MCPServer

mcp = MCPServer("Hotel Server")


HOTELS = [
    {
        "name": "Demo Bayfront Hotel",
        "city": "miami",
        "price_per_night": 175,
    },
    {
        "name": "Demo Luxury Suites",
        "city": "miami",
        "price_per_night": 250,
    },
    {
        "name": "Demo Downtown Hotel",
        "city": "miami",
        "price_per_night": 190,
    },
]


@mcp.tool()
def search_hotels(city: str, max_price: int) -> list[dict]:
    """Search sample hotels within a nightly budget."""

    return [
        hotel
        for hotel in HOTELS
        if hotel["city"] == city.lower()
        and hotel["price_per_night"] <= max_price
    ]
    

if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        host="127.0.0.1",
        port=8002,
    )