
import os
from mcp.server.fastmcp import FastMCP

# Create MCP server
mcp = FastMCP("BurgerKingSales")

@mcp.tool()
def get_project_info() -> str:
    """Return information about the Burger King Sales Analytics project."""
    return (
        "Project: Burger King Sales Analytics\n"
        "Data model: Power BI semantic model\n"
        "Core metrics: Gross Sales, Net Sales, "
        "Total Discounts, Refund Amount, Total Orders"
    )

if __name__ == "__main__":
    # Listen on all network interfaces for Azure hosting
    mcp.settings.host = "0.0.0.0"
    mcp.settings.port = int(os.getenv("PORT", "8000"))

    # Use remote Streamable HTTP transport
    mcp.run(transport="streamable-http")
