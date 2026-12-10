number = int(input("Enter a whole number: "))

if number % 2 == 0:
    print("Even")
else:
    print("Odd")

if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")