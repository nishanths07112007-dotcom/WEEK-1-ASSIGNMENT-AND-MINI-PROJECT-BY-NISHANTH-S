# Simple ATM Simulator

correct_pin = 1983
balance = 500000000

def login():
    pin = int(input("Enter your PIN: "))

    if pin == correct_pin:
        print("Login Successful!")
        return True
    else:
        print("Incorrect PIN!")
        return False

def check_balance():
    print("Current Balance: Rs.", balance)

def deposit():
    global balance
    amount = float(input("Enter deposit amount: "))

    if amount > 0:
        balance += amount
        print("Amount Deposited Successfully!")
        print("New Balance: Rs.", balance)
    else:
        print("Enter a valid amount!")

def withdraw():
    global balance
    amount = float(input("Enter withdrawal amount: "))

    if amount <= 0:
        print("Enter a valid amount!")
    elif amount > balance:
        print("Insufficient Balance!")
    else:
        balance -= amount
        print("Withdrawal Successful!")
        print("Remaining Balance: Rs.", balance)

def atm_menu():
    while True:
        print("\n--- ATM MENU ---")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            check_balance()

        elif choice == 2:
            deposit()

        elif choice == 3:
            withdraw()

        elif choice == 4:
            print("Thank you for using ATM!")
            break

        else:
            print("Invalid Choice!")

if login():
    atm_menu()