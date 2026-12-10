age = int(input("Enter your age: "))
has_id = input("Do you have an ID? (yes/no): ")
if age < 18:
    print("Sorry, 18+ only")
elif has_id == "yes" :
    print("Welcome bro!")
else:
    print("Show your ID, please.")