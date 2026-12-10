a = float(input("Enter a: "))
b = float(input("Enter b: "))
c = float(input("Enter c: "))

if a <= 0 or b <= 0 or c <= 0:
    print("Not a triangle")

elif a + b <= c or a + c <= b or b + c <= a:
    print("Not a triangle")

else:
    if a == b == c:
        print("Equilateral")
    elif a == b or b == c or a == c:
        print("Isosceles")
    else:
        print("Scalene")

    if a > b:
        a, b = b, a
    if b > c:
        b, c = c, b
    if a > b:
        a, b = b, a

    if abs(a**2 + b**2 - c**2) < 0.001:
        print("Right-angled")
    elif a**2 + b**2 > c**2:
        print("Acute")
    else:
        print("Obtuse")