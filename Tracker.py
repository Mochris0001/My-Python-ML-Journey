def week_activity():
    for i in range(len(study)):
        print(f"You read {study[i]} for {hours_of_study[i]} hours")

study = []
hours_of_study = []

new_entry = input("Do you want to make a entry?\n").lower()

while new_entry == "yes":
    what_do_you_study = input("What do you study today?\n")
    how_many_hours_of_study = int(input("How hours do you study today?\n"))
    study.append(what_do_you_study)
    hours_of_study.append(how_many_hours_of_study)

    another_entry = input("Do you still want to make another entry?\n").lower()
    if another_entry == "no":
        new_entry = "no"

    while another_entry != "no" and another_entry != "yes":
        another_entry = input("Do you still want to make another entry?\n").lower()
        if another_entry == "no":
            new_entry = "no"
        elif another_entry == "yes":
            new_entry = "yes"
        else:
            print("You entered the wrong Input, \nDo you still want to make another entry? \nYes or No")

week_activity()