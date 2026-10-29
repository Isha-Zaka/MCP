
import asyncio

from mcp import Client, StdioServerParameters


async def main():

    # 1. Configure how to launch the MCP server
    server = StdioServerParameters(
        command="uv",
        args=["run", "server.py"],
    )

    # 2. Connect to the MCP server
    async with Client(server) as client:

        print("Connected to MCP server!")

        # 3. Discover available tools
        tools = await client.list_tools()

        print("\nAvailable tools:")
        for tool in tools.tools:
            print(f"- {tool.name}")
            print(f"  Description: {tool.description}")
            print(f"  Input schema: {tool.input_schema}")

        # 4. Execute search_products
        result = await client.call_tool(
            "search_products",
            {"query": "mouse"}
        )

        print("\nSearch result:")
        print(result.structured_content)

        # 5. Execute get_product_price
        result = await client.call_tool(
            "get_product_price",
            {"product_id": 2}
        )

        print("\nProduct price:")
        # print(result.structured_content)
        print("Content:", result.content)
        print("Structured content:", result.structured_content)
        print("Is error:", result.is_error)

        # 6. Execute check_inventory
        result = await client.call_tool(
            "check_inventory",
            {"product_id": 2}
        )

        print("\nInventory:")
        # print(result.structured_content)
        print("Content:", result.content)
        print("Structured content:", result.structured_content)
        print("Is error:", result.is_error)


if __name__ == "__main__":
    asyncio.run(main())
