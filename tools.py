from agents import function_tool
import random

# Fake accounts database
accounts = {
    "1001": {"name": "Hamza", "balance": 5000},
    "1002": {"name": "Laiba", "balance": 3000},
    "1003": {"name": "Ali", "balance": 7000},
}

@function_tool
def transfer_money(from_account: str, to_account: str, amount: float) -> dict:
    """Transfer money between accounts"""
    if from_account not in accounts:
        return {"success": False, "message": "❌ Invalid From Account number."}
    if to_account not in accounts:
        return {"success": False, "message": "❌ Invalid To Account number."}
    if accounts[from_account]["balance"] < amount:
        return {"success": False, "message": "❌ Insufficient funds."}

    accounts[from_account]["balance"] -= amount
    accounts[to_account]["balance"] += amount
    return {
        "success": True,
        "message": f"✅ {amount} sent from {from_account} to {to_account}",
        "from_balance": accounts[from_account]["balance"],
        "to_balance": accounts[to_account]["balance"],
        "transaction_id": random.randint(100000, 999999)
    }

@function_tool
def check_balance(account_number: str) -> dict:
    """Check account balance"""
    if account_number not in accounts:
        return {"success": False, "message": "❌ Invalid Account number."}
    return {"success": True, "balance": accounts[account_number]["balance"]}
