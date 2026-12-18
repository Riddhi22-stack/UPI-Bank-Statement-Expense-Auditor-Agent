import pandas as pd
from pathlib import Path

# Locate the main project folder
BASE_DIR = Path(__file__).resolve().parents[2]

# Locate the CSV file
CSV_PATH = BASE_DIR / "data" / "transactions.csv"


# Function to load transaction data
def load_transactions(file_name: str = "transactions.csv"):
    data_dir = (
        Path(__file__).resolve().parents[2] / "data"
    ).resolve()

    csv_path = (data_dir / file_name).resolve()

    # Restrict access to CSV files inside the data folder
    if not csv_path.is_relative_to(data_dir):
        raise ValueError("Access outside data folder is not allowed.")

    if csv_path.suffix.lower() != ".csv":
        raise ValueError("Only CSV files are supported.")

    if not csv_path.is_file():
        raise FileNotFoundError(f"File not found: {file_name}")
    df = pd.read_csv(csv_path)

    # Convert columns into appropriate data types
    df["date"] = pd.to_datetime(df["date"])
    df["amount"] = pd.to_numeric(df["amount"])

    # Standardize transaction type
    df["type"] = df["type"].str.strip().str.upper()

    return df


# Define expense categories and keywords
CATEGORY_RULES = {
    "Food & Dining": ["swiggy", "zomato", "restaurant", "cafe"],
    "Shopping": ["amazon", "myntra", "flipkart", "ajio"],
    "Travel": ["uber", "ola", "metro", "irctc", "rapido"],
    "Entertainment": ["netflix", "spotify", "hotstar", "cinema"],
    "Bills & Utilities": ["electricity", "recharge", "water", "wifi"],
    "Groceries": ["bigbasket", "blinkit", "zepto", "grocery"]
}


# Function to identify the expense category
def get_category(description):

    description = str(description).lower().strip()

    for category, keywords in CATEGORY_RULES.items():

        for keyword in keywords:

            if keyword in description:
                return category

    return "Others"


# Tool 1: Categorize expenses
def categorize_csv(file_name: str = "transactions.csv"):

    df = load_transactions(file_name)

    # Select only debit transactions
    expenses = df[df["type"] == "DEBIT"].copy()

    # Assign category to every expense
    expenses["category"] = expenses["description"].apply(get_category)

    # Calculate category-wise spending
    category_totals = expenses.groupby("category")["amount"].sum()

    # Sort spending from highest to lowest
    category_totals = category_totals.sort_values(ascending=False)

    # Calculate total expenditure
    total_spend = expenses["amount"].sum()

    # Return structured results
    return {
        "total_spend": float(total_spend),
        "expense_count": len(expenses),
        "category_totals": {
            category: float(amount)
            for category, amount in category_totals.items()
        }
    }


# Tool 2: Detect potential duplicate transactions
def find_duplicates(file_name: str = "transactions.csv"):

    df = load_transactions(file_name)

    # Select only debit transactions
    expenses = df[df["type"] == "DEBIT"].copy()

    # Standardize transaction descriptions
    expenses["description"] = (
        expenses["description"].str.lower().str.strip()
    )

    # Identify duplicate transactions
    duplicates = expenses[
        expenses.duplicated(
            subset=["date", "description", "amount"],
            keep="first"
        )
    ].copy()

    # Calculate duplicate transaction count
    duplicate_count = len(duplicates)

    # Calculate potential extra expenditure
    duplicate_amount = duplicates["amount"].sum()

    # Convert dates into string format
    duplicates["date"] = duplicates["date"].dt.strftime(
        "%Y-%m-%d"
    )

    # Return structured results
    return {
        "duplicate_count": duplicate_count,
        "duplicate_amount": float(duplicate_amount),
        "duplicate_transactions": duplicates.to_dict(
            orient="records"
        )
    }


# Tool 3: Calculate monthly burn rate
def monthly_burn(file_name: str = "transactions.csv"):

    df = load_transactions(file_name)
    # Extract year and month from transaction date
    df["month"] = df["date"].dt.to_period("M")

    monthly_report = []

    # Group transactions by month
    for month, group in df.groupby("month"):

        # Select debit transactions
        expenses = group[group["type"] == "DEBIT"]

        # Select credit transactions
        income = group[group["type"] == "CREDIT"]

        # Calculate total monthly spending
        total_spend = expenses["amount"].sum()

        # Calculate total monthly income
        total_income = income["amount"].sum()

        # Calculate days covered by transaction records
        start_date = group["date"].min()
        end_date = group["date"].max()

        days_covered = (end_date - start_date).days + 1

        # Calculate average daily burn rate
        daily_burn = total_spend / days_covered

        # Calculate net cash flow
        net_cash_flow = total_income - total_spend

        # Store monthly results
        monthly_report.append({
            "month": str(month),
            "total_spend": float(total_spend),
            "total_income": float(total_income),
            "days_covered": int(days_covered),
            "daily_burn_rate": round(float(daily_burn), 2),
            "net_cash_flow": float(net_cash_flow),
            "expense_count": len(expenses)
        })

    return {
        "monthly_report": monthly_report
    }

# Test our function
# Test our financial analysis functions
if __name__ == "__main__":

    # Test Tool 1
    result = categorize_csv()

    print("EXPENSE CATEGORIZATION REPORT")

    print("\nTotal Spending: Rs.", result["total_spend"])

    print("Total Expense Transactions:", result["expense_count"])

    print("\nCategory-wise Spending:")

    for category, amount in result["category_totals"].items():
        print(f"{category}: Rs. {amount}")

    # Test Tool 2
    duplicate_result = find_duplicates()

    print("\n" + "=" * 50)

    print("\nDUPLICATE TRANSACTION REPORT")

    print("\nPotential Duplicate Count:",
          duplicate_result["duplicate_count"])

    print("Potential Duplicate Amount: Rs.",
          duplicate_result["duplicate_amount"])

    print("\nDuplicate Transaction Details:")

    for transaction in duplicate_result["duplicate_transactions"]:
        print(transaction)


    # Test Tool 3
    burn_result = monthly_burn()

    print("\n" + "=" * 50)

    print("\nMONTHLY BURN RATE REPORT")

    for report in burn_result["monthly_report"]:

        print("\nMonth:", report["month"])

        print("Total Spending: Rs.",
              report["total_spend"])

        print("Total Income: Rs.",
              report["total_income"])

        print("Days Covered:",
              report["days_covered"])

        print("Daily Burn Rate: Rs.",
              report["daily_burn_rate"])

        print("Net Cash Flow: Rs.",
              report["net_cash_flow"])

        print("Expense Transactions:",
              report["expense_count"])