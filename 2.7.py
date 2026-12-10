a = float(input("a: "))
b = float(input("b: "))

result1 = (a + b) ** 2 / (a - b)
result2 = a + b ** 2 / a - b

print(f"{result1:.3f}")
print(f"{result2:.3f}")