from mcp.server import MCPServer

mcp = MCPServer("Flight Server")

FLIGHTS = [
    {
        "flight_id": "DEMO101",
        "origin": "IAD",
        "destination": "MIA",
        "price": 275,
    },
    {
        "flight_id": "DEMO102",
        "origin": "IAD",
        "destination": "MIA",
        "price": 315,
    },
    {
        "flight_id": "DEMO103",
        "origin": "IAD",
        "destination": "SFO",
        "price": 420,
    },
]


@mcp.tool()
def search_flights(origin: str, destination: str) -> list[dict]:
    """Search sample flights between two airports."""

    return [
        flight
        for flight in FLIGHTS
        if flight["origin"] == origin.upper()
        and flight["destination"] == destination.upper()
    ]


if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        host="127.0.0.1",
        port=8001
    )