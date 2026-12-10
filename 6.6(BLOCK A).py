# TASK 1 — AGE CATEGORY

age = int(input("Enter your age: "))

if age < 0:
    print("Invalid age")
elif age < 12:
    print("Child")
elif age < 18:
    print("Teen")
elif age < 65:
    print("Adult")
else:
    print("Senior")


# TASK 2 — WATER STATE

temp = float(input("Enter temperature: "))

if temp <= 0:
    print("Ice")
elif temp < 100:
    print("Liquid")
else:
    print("Steam")


# TASK 3 — EXAM RESULT

score = int(input("Enter score: "))

if score < 0 or score > 100:
    print("Invalid score")
elif score < 50:
    print("Fail")
elif score < 70:
    print("Pass")
elif score < 85:
    print("Merit")
else:
    print("Distinction")


# TASK 4 — COIN CHANGE

amount = int(input("Enter amount: "))

if amount < 0:
    print("Invalid amount")
else:
    hundreds = amount // 100
    remainder = amount % 100

    fifties = remainder // 50
    remainder = remainder % 50

    tens = remainder // 10

    print("100 rubles:", hundreds)
    print("50 rubles:", fifties)
    print("10 rubles:", tens)


# TASK 5 — SEASON

month = int(input("Enter month (1-12): "))

if month < 1 or month > 12:
    print("Invalid month")
elif month == 12 or month == 1 or month == 2:
    print("Winter")
elif month >= 3 and month <= 5:
    print("Spring")
elif month >= 6 and month <= 8:
    print("Summer")
else:
    print("Autumn")