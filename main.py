from agents import BankAgent
from ui import print_slip

def main():
    agent = BankAgent()

    print("🏦 Welcome to Bank Agent\n")
    from_acc = input("Enter From Account Number: ")
    to_acc = input("Enter To Account Number: ")
    amount = float(input("Enter Amount to Transfer: "))

    success, result = agent.transfer(from_acc, to_acc, amount)

    if success:
        print("✅ Transaction Successful!")
        print_slip(result)
    else:
        print(result)

if __name__ == "__main__":
    main()
