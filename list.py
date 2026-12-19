# names = ["Alicee", "Prexie","Jenny", "Dorcy", "Ann", "Ralph" ]
# print(names[0])
# print(names[4])

# names.insert(1, "Frank")
# print(names[5])

# print(names)

# for name in names:
#     print(name)

# user_guess_name = input("Hey Kindly guess a name in the list..\n").title()
# print(user_guess_name)

# if user_guess_name in names:
#     print(f"The name you guessed {user_guess_name} is in the list...")
# else:
#     print(f"The name you guessed {user_guess_name} is not in the list...")
# def add_color():
#     new_colors = input("What color whould you like to put in the list?\n")

colors = []

new_colors = input("What color whould you like to put in the list?\n")
colors.append(new_colors)

do_you_still_want_to_add =  input("do you still want to add a colour to the list?\n").lower()

while do_you_still_want_to_add == "yes":
    new_colors = input("What color whould you like to put in the list?\n")
    colors.append(new_colors)
    do_you_still_want_to_add =  input("do you still want to add a colour to the list?\n").lower()
    if do_you_still_want_to_add == "no":
        do_you_still_want_to_add = "yes"


print(colors)