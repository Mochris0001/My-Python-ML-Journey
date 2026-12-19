print("Hello Welcome to Data saving center!\n" \
"let get some of your informations!")

user_choice = str(input("To continue with this service, press y, to stop press n\n")).lower()

while user_choice != "y" and user_choice != "n" :
    user_choice = str(input("To continue with this service, press y, to stop press n\n")).lower()

if user_choice == "y":
    print("Thank you, Let's Continue")
    Name = str(input("Whate is your name?\n"))
    Age = int(input("How old are you?\n"))
    Color = str(input("What is your favorite color?\n"))
    City = str(input("What is your favorite city?\n"))
    Food = str(input("What is your favorite food?\n"))
    print(f"Here are all the data saved\n" \
    f"Name: {Name}\n" \
    f"Age: {Age}\n" \
    f"Color: {Color}\n" \
    f"City: {City}\n" \
    f"Food: {Food}\n")
    print("Thank you for using our service, do have a nice day!\n")
elif user_choice == "n":
    print("Thank you for your answer, do have a nice day!")