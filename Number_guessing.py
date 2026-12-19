import random
computer_choice = random.randint(1, 100)

print("Welcome to our number guessing game!")
gamer_name = (input("What is your name?\n"))
user_number =int(input(f"Hello {gamer_name}\n"
                    "Your role is to guess the computer choice number, please enter a number\n"))
attempts = 1
while user_number != computer_choice:
    attempts += 1
    if user_number > computer_choice:
        print("Your choice number is greater than the computer's number")
        user_number =int(input("Enter another another number\n"))
    else:
        print("Your choice number is less than the computer's number")
        user_number =int(input("Enter another another number\n"))


print(f"Congratulations {gamer_name}!\n" \
      f"You guessed right finaly, the computer number is {computer_choice}\n")
if attempts <= 5:
    print(f"You are awesome to have guessed it {attempts} times, keep the good work\n")
else:
    print("You are terible at guessing game\n"
          "you can do better please!\n"
          f"total times attempted is {attempts}\n"
          "you suck at this game \n")