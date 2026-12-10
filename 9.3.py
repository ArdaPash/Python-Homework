n = int(input("Enter a number: "))

found = False

for i in range(1, 10):
    for j in range(1, 10):
        if i * j == n:
            print(f"{i}x{j}", end=" ")
            found = True

if not found:
    print("not in the table")