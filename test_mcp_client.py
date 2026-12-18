import asyncio
import sys
from pathlib import Path
from fastmcp import Client
from fastmcp.client.transports import StdioTransport

# Locate the MCP server file
SERVER_PATH = Path(__file__).resolve().parent / "mcp_server.py"


async def main():

    # Configure communication with the MCP server
    transport = StdioTransport(
        command=sys.executable,
        args=[str(SERVER_PATH)]
    )

    # Create an MCP client
    client = Client(transport)

    # Establish connection with the MCP server
    async with client:

        print("Connected to MCP Server Successfully!")

        # Discover available MCP tools
        tools = await client.list_tools()

        print("\nAVAILABLE MCP TOOLS:")

        for tool in tools:
            print("\nTool Name:", tool.name)
            print("Description:", tool.description)

        # Execute Tool 1
        print("\n" + "=" * 50)
        print("EXPENSE CATEGORIZATION")

        result = await client.call_tool(
            "categorize_expenses",
            {"file_name": "january_statement.csv"}
        )

        print(result.data)

        # Execute Tool 2
        print("\n" + "=" * 50)
        print("DUPLICATE DETECTION")

        result = await client.call_tool(
            "detect_duplicates",
            {"file_name": "january_statement.csv"}
        )

        print(result.data)

        # Execute Tool 3
        print("\n" + "=" * 50)
        print("MONTHLY BURN RATE")

        result = await client.call_tool(
            "calculate_monthly_burn",
            {"file_name": "january_statement.csv"}
        )

        print(result.data)


if __name__ == "__main__":
    asyncio.run(main())