import asyncio
import sys
import os
from pathlib import Path

from langchain_mcp_adapters.client import MultiServerMCPClient


# Locate project directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Locate data directory
DATA_DIR = BASE_DIR / "data"

# Locate local MCP server
SERVER_PATH = Path(__file__).resolve().parent / "mcp_server.py"


# Configure both MCP servers
def create_mcp_client():

    client = MultiServerMCPClient({

        "expense_auditor": {
            "command": sys.executable,
            "args": [str(SERVER_PATH)],
            "transport": "stdio"
        },

        "filesystem": {
            "command": "cmd.exe",
            "args": [
                "/c",
                "npx",
                "-y",
                "@modelcontextprotocol/server-filesystem",
                str(DATA_DIR)
            ],
            "transport": "stdio",
            "env": dict(os.environ)
        }

    })

    return client


# Discover and filter MCP tools
async def get_mcp_tools():

    client = create_mcp_client()

    tools = await client.get_tools()

    # Only expose tools required by our agent
    allowed_tools = {
        "categorize_expenses",
        "detect_duplicates",
        "calculate_monthly_burn",
        "list_directory",
        "read_text_file"
    }

    selected_tools = [
        tool for tool in tools
        if tool.name in allowed_tools
    ]

    return selected_tools


# Test multi-server MCP integration
async def main():

    tools = await get_mcp_tools()

    print("MCP Tools Loaded Successfully!")

    print("\nTotal Selected Tools:", len(tools))

    print("\nAVAILABLE TOOLS:")

    for tool in tools:

        print("\nTool Name:", tool.name)

        print("Description:", tool.description)

    # Create a dictionary of available tools
    tool_map = {
        tool.name: tool for tool in tools
    }

    # Test Filesystem MCP server
    print("\n" + "=" * 50)
    print("FILESYSTEM TOOL TEST")

    files = await tool_map["list_directory"].ainvoke({
        "path": str(DATA_DIR)
    })

    print(files)

    # Test local Expense Auditor MCP server
    print("\n" + "=" * 50)
    print("EXPENSE AUDITOR TOOL TEST")

    result = await tool_map["categorize_expenses"].ainvoke({
        "file_name": "january_statement.csv"
    })

    print(result)

if __name__ == "__main__":
    asyncio.run(main())