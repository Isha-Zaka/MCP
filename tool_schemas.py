
from datetime import date
from typing import Annotated, Literal

from pydantic import Field
from mcp.server import MCPServer

mcp = MCPServer("Flight Search MCP Server")

# Sample data, not live airline availability
FLIGHTS = [
    {
        "flight": "DEMO101",
        "origin": "IAD",
        "destination": "SFO",
        "cabin": "economy",
        "nonstop": True,
        "price": 320,
    },
    {
        "flight": "DEMO202",
        "origin": "IAD",
        "destination": "SFO",
        "cabin": "economy",
        "nonstop": False,
        "price": 250,
    },
    {
        "flight": "DEMO303",
        "origin": "IAD",
        "destination": "SFO",
        "cabin": "business",
        "nonstop": True,
        "price": 910,
    },
]


@mcp.tool()
def search_flights(
    origin: Annotated[
        str,
        Field(
            pattern=r"^[A-Z]{3}$",
            description="Departure airport IATA code, e.g. IAD",
        ),
    ],
    destination: Annotated[
        str,
        Field(
            pattern=r"^[A-Z]{3}$",
            description="Arrival airport IATA code, e.g. SFO",
        ),
    ],
    departure_date: date,
    passengers: Annotated[
        int,
        Field(ge=1, le=6, description="Number of passengers"),
    ] = 1,
    cabin: Literal["economy", "business"] = "economy",
    nonstop_only: bool = False,
) -> dict:
    """Search sample flights by route, date, and preferences."""

    # Business validation
    if origin == destination:
        raise ValueError("Origin and destination cannot be the same")

    if departure_date < date.today():
        raise ValueError("Departure date cannot be in the past")

    # Filter sample flights
    matches = [
        {
            **flight,
            "total_price": flight["price"] * passengers,
        }
        for flight in FLIGHTS
        if flight["origin"] == origin
        and flight["destination"] == destination
        and flight["cabin"] == cabin
        and (not nonstop_only or flight["nonstop"])
    ]

    return {
        "departure_date": departure_date.isoformat(),
        "passengers": passengers,
        "flights": matches,
    }


if __name__ == "__main__":
    mcp.run()
