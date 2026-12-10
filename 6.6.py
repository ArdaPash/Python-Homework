p = input("Enter password: ")

if len(p) == 0:
    print("Invalid")
elif len(p) < 8:
    print("Weak")
else:
    uppercase = p != p.lower()
    non_letter = not p.isalpha()

    if uppercase and non_letter:
        print("Strong")
    elif uppercase or non_letter:
        print("Medium")
    else:
        print("Weak")