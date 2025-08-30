print("Select your ride:")
print("1. Bike")
print("2. Car")
choice=int(input("Enter your choice:"))
if (choice==1):
    print("What type of bike?")
    print("1. Motorcycle\n")
    print("2. Moped\n")
    choice2=int(input("Enter your choice 2:"))
    if choice2==1:
        print("You have selected the motorcycle.")
    else:
        print("You have selected the moped.")
elif(choice==2):
    print("What type of car?")
    print("1. Honda")
    print("2. Toyota")
    choice3=int(input("Enter your choice 3:"))
    if choice3==1:
        print("You have selected the Honda.")
    else:
        print("You have selected the Toyota.")
else:
    print("Invalid Response!")

