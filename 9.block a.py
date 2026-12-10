n = 5

print("   ", end="")
for c in range(1, n + 1):
    print(f"{c:3}", end="")
print()

for r in range(1, n + 1):
    print(f"{r:3}", end="")
    for c in range(1, n + 1):
        print(f"{r + c:3}", end="")
    print()

