print("==================================")
print("     WELCOME TO PYTHON BANK")
print("==================================\n")

user_name = input("Enter Your Name: ")
user_pin = input("Create Your Pin: ").lower()
initial_balance = int(input("What is your initial balance: $"))

print() #This is for empty line

print(f"Welcome to Python Bank dear {user_name}\n"
      "Your account has been created succefully")

print() #This is for empty line

print("==================================")
print("     WELCOME TO PYTHON BANK")
print("==================================\n")

check_pin = input("Enter your pin to continue: ").lower()
while user_pin != check_pin:
    print("You've entered the wrong pin \nTry again you dummy")
    print() #This is for empty line
    check_pin = input("Enter your pin to continue: ").lower()

print() #This is for empty line

print("==================================")
print("       HERE ARE OUR SEVICE")
print("==================================\n")

proceed = input("Do You want to proceed? Yes or No: ").lower()
while proceed != "yes" and proceed != "no":
    proceed = input("Do You want to proceed? Yes or No: ").lower()

if proceed == "no":
    print() #This is for empty line
    print(f"You are trying to logout {user_name}")
    print() #This is for empty line

    logout = input("Do you want to log out now, Yes or No: ")
    if logout == "yes":
        print(f"Thank you for banking with us {user_name}")
        print() #This is for empty line
elif proceed == "yes":
    while proceed == "yes":
        print ("1. Check Balance\n2. Deposite Money\n3. Withdraw Money\n4. Transfer Money\n5. Exit\n")
        user_service_choice = int(input("What service do you want to perform\nEnter the number here 1 - 5: "))
        print() #This is for empty line

        if user_service_choice == 5:
            print(f"You are trying to logout {user_name}")
            logout = input("Do you want to log out now, Yes or No: ")
            print() #This is for empty line
            if logout == "yes":
                print(f"Thank you for banking with us {user_name}")
                proceed = "no"
                print() #This is for empty line

        if user_service_choice == 1:
            print(f"Dear {user_name} your accout balance is {initial_balance}")
            print() #This is for empty line

        elif user_service_choice == 2:
            additional_deposite = int(input(f"Dear {user_name} how much are you willing to deposite with us today: $"))
            print("Thank you for your deposite\n" \
            f"your new account balance is: ${additional_deposite + initial_balance}")
            initial_balance = initial_balance + additional_deposite

        elif user_service_choice == 3:
            amount_to_withdraw = int(input(f"How much are you willing to withdraw from your balance of ${initial_balance} : $"))
            print() #This is for empty line
            while amount_to_withdraw > initial_balance:
                print("Can't You see Your balance?\nAre you a thief?")
                print() #This is for empty line
                amount_to_withdraw = int(input(f"How much are you willing to withdraw from your balance of ${initial_balance} : $"))
                print() #This is for empty line
                
            if amount_to_withdraw <= initial_balance:
                print("Thank you for using our service\n"
                f"here is your ${amount_to_withdraw}\n")
                print(f"Your balance is: ${initial_balance - amount_to_withdraw}")
                initial_balance = initial_balance - amount_to_withdraw
                print() #This is for empty line
            
        elif user_service_choice == 4:
            person_to_transfer = input("Who do you want to transfer to: ")
            amount_to_transfer = int(input(f"How much would you like to transfer to {person_to_transfer} : $"))

            while amount_to_transfer > initial_balance:
                print("Can't You see Your balance?\nAre you a thief?")
                print() #This is for empty line
                amount_to_transfer = int(input(f"How much would you like to transfer to {person_to_transfer} : $"))
                print() #This is for empty line
                
            if amount_to_transfer <= initial_balance:
                print("Thank you for using our service\n"
                f"The total amount of ${amount_to_transfer} has been transfered to {person_to_transfer}\n")
                print(f"Your balance is: ${initial_balance - amount_to_transfer}")
                initial_balance = initial_balance - amount_to_transfer
                print() #This is for empty line