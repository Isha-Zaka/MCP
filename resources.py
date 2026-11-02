
import asyncio
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters
from mcp.server import MCPServer
from mcp.types import TextResourceContents


mcp = MCPServer("Company Knowledge Server")

# Sample company data
POLICIES = {
    "remote-work": "Employees may work remotely with manager approval.",
    "expenses": "Submit business expenses within 30 days.",
}

TEAMS = {
    "engineering": {
        "department": "Engineering",
        "support_channel": "#engineering-help",
    },
    "hr": {
        "department": "Human Resources",
        "support_channel": "#hr-help",
    },
}


# 1. Static resource
@mcp.resource(
    "company://handbook",
    mime_type="text/markdown",
)
def employee_handbook() -> str:
    """Company employee handbook."""
    return """
# Employee Handbook

Working Hours: 9 AM - 5 PM
Annual Leave: 20 days
Remote Work: Requires manager approval
"""


# 2. Resource template
@mcp.resource(
    "company://policies/{topic}",
    mime_type="text/plain",
)
def get_policy(topic: str) -> str:
    """Read a company policy by topic."""
    return POLICIES.get(topic, "Policy not found")


# 3. Structured JSON resource template
@mcp.resource(
    "company://teams/{department}",
    mime_type="application/json",
)
def get_team(department: str) -> dict:
    """Read department information."""
    return TEAMS.get(department, {"error": "Department not found"})


# 4. MCP client demonstration
async def run_client():

    server = StdioServerParameters(
        command=sys.executable,
        args=[str(Path(__file__).resolve())],
    )

    async with Client(server) as client:

        # Discover static resources
        resources = await client.list_resources()

        print("\nStatic resources:")
        for resource in resources.resources:
            print(resource.uri)

        # Discover resource templates
        templates = await client.list_resource_templates()

        print("\nResource templates:")
        for template in templates.resource_templates:
            print(template.uri_template)

        # Read specific resources
        for uri in [
            "company://handbook",
            "company://policies/remote-work",
            "company://teams/engineering",
        ]:
            result = await client.read_resource(uri)

            print(f"\nResource: {uri}")

            for item in result.contents:
                if isinstance(item, TextResourceContents):
                    print(item.text)


if __name__ == "__main__":
    if "--client" in sys.argv:
        asyncio.run(run_client())
    else:
        mcp.run()
