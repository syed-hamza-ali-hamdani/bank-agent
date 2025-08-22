def print_slip(slip):
    print("\n===== 🏦 Transaction Slip =====")
    print(f"Slip ID   : {slip['id']}")
    print(f"From      : {slip['from']}")
    print(f"To        : {slip['to']}")
    print(f"Amount    : {slip['amount']} Rs")
    print(f"Date      : {slip['date']}")
    print("===============================\n")

    # Save slip to file
    with open(f"slip_{slip['id']}.txt", "w") as f:
        f.write("===== 🏦 Transaction Slip =====\n")
        for key, value in slip.items():
            f.write(f"{key}: {value}\n")
        f.write("===============================\n")
    print(f"📥 Slip saved as slip_{slip['id']}.txt")
