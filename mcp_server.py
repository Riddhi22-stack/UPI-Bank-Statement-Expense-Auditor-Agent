from fastmcp import FastMCP

from expense_tools import (
    categorize_csv,
    find_duplicates,
    monthly_burn
)


# Create MCP server
mcp = FastMCP("UPI Expense Auditor")


# MCP Tool 1: Expense categorization
@mcp.tool()
def categorize_expenses(
    file_name: str = "transactions.csv"
) -> dict:
    """
    Categorize bank and UPI expenses from a CSV file
    and return total spending and category-wise expenditure.

    Args:
        file_name: Name of the CSV file inside the data folder.
    """
    return categorize_csv(file_name)


# MCP Tool 2: Duplicate detection
@mcp.tool()
def detect_duplicates(
    file_name: str = "transactions.csv"
) -> dict:
    """
    Identify potential duplicate debit transactions
    based on date, description and amount.

    Args:
        file_name: Name of the CSV file inside the data folder.
    """
    return find_duplicates(file_name)


# MCP Tool 3: Monthly burn rate
@mcp.tool()
def calculate_monthly_burn(
    file_name: str = "transactions.csv"
) -> dict:
    """
    Calculate monthly spending, income, average
    daily burn rate and net cash flow.

    Args:
        file_name: Name of the CSV file inside the data folder.
    """
    return monthly_burn(file_name)


# Start MCP server
if __name__ == "__main__":
    mcp.run(transport="stdio")