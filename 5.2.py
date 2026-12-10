a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
c = int(input("Enter the third number: "))

if a > b:
    largest = a
else:
    largest = b

if c > largest:
    largest = c

print("The largest number is:", largest)