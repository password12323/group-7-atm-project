import sys
users={
    "1001":{"name": "Admin", "pin": 3421, "balance": 20000.0}
}
def run_atm_session(acc_num):
    while True:
        print("\n--- TRANSACTION MENU ---")
        print("1. Check Balance")
        print("2. Withdraw Money")
        print("3. Deposit Money")
        print("4. Update PIN")  # New requirement added
        print("5. Logout")
        choice =input("Enter Your Choice [1-5]: ")
        if choice == "1":
            current_bal = users[acc_num]['balance']
            print(f"Your Balance is: {current_bal}")
        elif choice == "2":
            amount = float(input("Enter Amount to Withdraw: "))
            if amount <= users[acc_num]["balance"]:
                users[acc_num]["balance"] -= amount
                print(f"Please collect your Cash. Your New Balance is: {users[acc_num]['balance']}")
            else:
                print("Insufficient Balance!")
        elif choice == "3":
            amount = float(input("Enter Amount to Deposit: "))
            users[acc_num]["balance"] += amount
            print(f"Deposit Successful. Your New Balance is: {users[acc_num]['balance']}")
        elif choice == "4":
            new_pin = int(input("Enter your NEW 4-digit PIN: "))
            users[acc_num]["pin"] = new_pin
            print("PIN updated successfully!")
        elif choice == "5":
            print("Logged Out")
            print("Thank you for using Group 7's ISM 112 ATM software.\nHave a good day!")
            break
        else:
            print("\nInvalid Selection.\nPlease Choose from Options 1-5.")
def main():
    print("Welcome to Group 7's ISM 112 ATM Software")
    while True:
        print("\n    MAIN MENU    ")
        print("1. Create New Account")
        print("2. Login to Existing Account")
        print("3. Exit")
        main_choice =(input("Enter your choice [1-3]: "))
        if main_choice == "1":
            acc_num = input("Enter a New Account Number: ")
            name=input("Enter Full Name: ")
            new_pin =int(input("Create a 4-digit PIN: "))
            users[acc_num] = {"name": name, "pin": new_pin, "balance": 0.0}
            print(f"Account created successfully for {name}!")
        elif main_choice == "2":
            acc_num = input("Enter Account Number: ")
            if acc_num in users:
                provided_pin = int(input("Enter your 4-digit PIN: "))
                if provided_pin == users[acc_num]["pin"]:
                    print(f"\nPin Accepted!.Welcome,{users[acc_num]['name']}!")
                    run_atm_session(acc_num)
                else:
                        print("Incorrect PIN!")
            else:
                print("Account not found!")
        elif main_choice == "3":
            print("Session Ended.\nThank you for using Group 7's ISM 112 ATM software")
            sys.exit()
        else:
            print("\nInvalid Selection.\nPlease choose from options 1-3.")
main()
