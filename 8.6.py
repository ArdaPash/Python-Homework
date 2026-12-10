password = input("Enter password: ")

has_upper = False
has_digit = False
has_symbol = False

for ch in password:
    if ch.isupper():
        has_upper = True
    elif ch.isdigit():
        has_digit = True
    elif not ch.isalpha() and not ch.isspace():
        has_symbol = True

count = has_upper + has_digit + has_symbol

if has_upper and has_digit and has_symbol and len(password) >= 8:
    print("Strong")
elif count >= 2:
    print("Medium")
else:
    print("Weak")