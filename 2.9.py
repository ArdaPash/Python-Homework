import math

bill = float(input("Bill amount: "))
tip_percent = float(input("Tip (%): "))
people = int(input("Number of people: "))

tip = bill * tip_percent / 100
total = bill + tip
per_person = math.ceil(total / people)
change = per_person * people - total

print("=== Split the Bill ===")
print(f"Tip: {tip:,.2f}")
print(f"Total: {total:,.2f}")
print(f"Each pays: {per_person}")
print(f"Change: {change:,.2f}")
print("======================")