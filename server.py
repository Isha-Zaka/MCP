from mcp.server import MCPServer


mcp = MCPServer("Ecommerce Server")


# Sample product data
products = {
    1: {"name": "Wireless Mouse", "price": 29.99, "stock": 15},
    2: {"name": "Mechanical Keyboard", "price": 89.99, "stock": 8},
    3: {"name": "USB-C Hub", "price": 45.00, "stock": 0},
}


# @mcp.tool()
# def search_from_name(query: str) -> list[dict]:
#     """Search products from name"""
    
#     return [
#     {"id": pid, **products} 
#     for pid, product in products.items() 
#     if query.lower() in product["name"].lower()
#     ]   

# 2. Tool: Search products
@mcp.tool()
def search_products(query: str) -> list[dict]:
    """Search products by their name."""
    return [
        {"id": pid, **product}
        for pid, product in products.items()
        if query.lower() in product["name"].lower()
    ]

# 3. Tool: Get product price
@mcp.tool()
def get_product_price(product_id: int) -> dict:
    """Get the price of a product using its ID."""
    product = products.get(product_id)

    if not product:
        return {"error": "Product not found"}

    return {
        "name": product["name"],
        "price": product["price"],
    }


# 4. Tool: Check inventory
@mcp.tool()
def check_inventory(product_id: int) -> dict:
    """Check product availability and stock quantity."""
    product = products.get(product_id)

    if not product:
        return {"error": "Product not found"}

    return {
        "name": product["name"],
        "in_stock": product["stock"] > 0,
        "quantity": product["stock"],
    }
    


# 5. Not exposed Tool: Check Ids
def check_ids(product_id: int) -> dict:
    """Check product availability and stock quantity."""
    product = products.get(product_id)

    if not product:
        return {"error": "Product not found"}

    return {
        "name": product["name"],
        "in_stock": product["stock"] > 0,
        "quantity": product["stock"],
    }


# 5. Start MCP server
if __name__ == "__main__":
    mcp.run()