# Users
accounts = {
    "1234": {"pin": "1111", "balance": 5000},  # Card 1
    "5678": {"pin": "2222", "balance": 3000}   # Card 2
}
# Main Program
print("====== Welcome to the ATM ======")
card = input("Enter your card number: ")


if card in accounts:
    pin = input("Enter your PIN: ")

    if pin == accounts[card]["pin"]:
        print("\nLogin successful!")
        balance = accounts[card]["balance"]

        # ATM menu
        while True:
            print("\n====== ATM MENU ======")
            print("1. Deposit")
            print("2. Withdraw")
            print("3. Check Balance")
            print("4. Exit")

            choice = input("Enter your choice (1-4): ")

            if choice == '1':
                amount = float(input("Enter amount to deposit: "))
                if amount <= 0:
                    print("Invalid Amount, Try Again!")
                    continue
                balance += amount
                print(f"₹{amount} deposited successfully!")

            elif choice == '2':
                amount = float(input("Enter amount to withdraw: "))
                if amount > balance:
                    print("Insufficient balance! Transaction skipped.")
                    continue
                balance -= amount
                print(f"₹{amount} withdrawn successfully!")

            elif choice == '3':
                print(f"Your current balance is: ₹{balance}")

            elif choice == '4':
                print("Thank you for using the ATM !")
                accounts[card]["balance"] = balance
                break

            else:
                print("Invalid choice! Please select 1 to 4.")
    else:
        print("Incorrect PIN. Access denied.")
else:
    print("Invalid card number. Please try again.")

 
 