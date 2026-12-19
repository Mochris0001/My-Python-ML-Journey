print()
User_name = input("Select a user name: ")
password = input("Enter a password of your Choice: ")
email = input("Enter your email address: ")
lenth_of_password =int(len(password))

while lenth_of_password < 8:
    print("Your pasword is too short")
    new_password = input("Enter a password of your Choice: ")
    password = new_password
    lenth_of_password = len(password)

age =  int(input("How old are you?: "))

if age >= 18:
    print(f"Dear {User_name} you are qualified!")
else:
    print(f"Dear {User_name} you are not qualified")
print()