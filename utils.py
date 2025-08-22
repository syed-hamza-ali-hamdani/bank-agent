import uuid
from datetime import datetime

# Fake database
accounts = {
    "12345": {"name": "Ali", "balance": 5000},
    "67890": {"name": "Hamza", "balance": 3000},
    "11111": {"name": "Ayesha", "balance": 10000},
}

def validate_account(account_number: str):
    return account_number in accounts

def transfer_funds(from_acc, to_acc, amount):
    if not validate_account(from_acc):
        return False, "❌ Invalid From Account number."
    if not validate_account(to_acc):
        return False, "❌ Invalid To Account number."
    if accounts[from_acc]["balance"] < amount:
        return False, "❌ Insufficient balance."

    # Transfer
    accounts[from_acc]["balance"] -= amount
    accounts[to_acc]["balance"] += amount

    # Generate slip
    slip = {
        "id": str(uuid.uuid4())[:8],
        "from": from_acc,
        "to": to_acc,
        "amount": amount,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    return True, slip
