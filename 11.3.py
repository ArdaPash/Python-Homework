a = input("First word: ")
b = input("Second word: ")

if len(a) != len(b):
    print("Not a rotation")
else:
    found = False

for k in range(len(a)):
    rotated = a[k:] + a[:k]

    if rotated ==b:
        print("Shift:",k)
        found = True
        break

if not found:
    print("Not a rotation")