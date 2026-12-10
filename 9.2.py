n = int(input("Enter N: "))

print("   ", end="")
for j in range(1, n + 1):
    print(f"{j:3}", end="")
print()

for i in range(1, n + 1):
    print(f"{i:3}", end="")
    for j in range(1, i + 1):
        print(f"{i * j:3}", end="")
    print()