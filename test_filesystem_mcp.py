import asyncio
import os
from pathlib import Path

from fastmcp import Client
from fastmcp.client.transports import StdioTransport


# Locate the main project folder
BASE_DIR = Path(__file__).resolve().parents[2]

# Locate the data folder
DATA_DIR = BASE_DIR / "data"

# Locate the transaction CSV file
CSV_PATH = DATA_DIR / "transactions.csv"


async def main():

    # Configure the Filesystem MCP server
    transport = StdioTransport(
        command="cmd.exe",
        args=[
            "/c",
            "npx",
            "-y",
            "@modelcontextprotocol/server-filesystem",
            str(DATA_DIR)
        ],
        env=dict(os.environ)
    )

    # Create MCP client
    client = Client(transport, timeout=120)

    # Connect to Filesystem MCP server
    async with client:

        print("Connected to Filesystem MCP Server!")

        # Discover available tools
        tools = await client.list_tools()

        print("\nAVAILABLE FILESYSTEM TOOLS:")

        for tool in tools:
            print("-", tool.name)

        # List files in the data directory
        print("\n" + "=" * 50)
        print("FILES IN DATA DIRECTORY:")

        result = await client.call_tool(
            "list_directory",
            {
                "path": str(DATA_DIR)
            }
        )

        for item in result.content:
            if item.type == "text":
                print(item.text)

        # Read the transaction CSV file
        print("\n" + "=" * 50)
        print("TRANSACTION CSV CONTENT:")

        result = await client.call_tool(
            "read_text_file",
            {
                "path": str(CSV_PATH)
            }
        )

        for item in result.content:
            if item.type == "text":
                print(item.text)


if __name__ == "__main__":
    asyncio.run(main())