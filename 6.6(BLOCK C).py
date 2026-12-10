# TASK 9 — TICKET OFFICE

age = int(input("Enter age: "))
day = input("Weekday or weekend: ")
hour = int(input("Enter hour: "))
student = input("Are you a student? (yes/no): ")

if age < 0 or age > 120:
    print("Invalid age")
elif day != "weekday" and day != "weekend":
    print("Invalid day")
elif hour < 0 or hour > 23:
    print("Invalid hour")
elif student != "yes" and student != "no":
    print("Invalid student status")
else:
    if age < 7:
        price = 0
    elif age < 18:
        price = 200
    elif age >= 65:
        price = 150
    else:
        price = 400

    if day == "weekend":
        price = price + 100

    if hour >= 18:
        price = price + 50

    if student == "yes":
        price = price * 0.5

    print("Ticket price:", price)


# TASK 10 — PERFECT DATE (BONUS)

day = int(input("Enter day: "))
month = int(input("Enter month: "))
year = int(input("Enter year: "))

if month < 1 or month > 12:
    print("Invalid date")
else:
    if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
        february = 29
    else:
        february = 28

    if month == 2:
        days_in_month = february
    elif month == 4 or month == 6 or month == 9 or month == 11:
        days_in_month = 30
    else:
        days_in_month = 31

    if day < 1 or day > days_in_month:
        print("Invalid date")
    else:
        total = day

        for m in range(1, month):
            if m == 2:
                total += february
            elif m == 4 or m == 6 or m == 9 or m == 11:
                total += 30
            else:
                total += 31

        print("Day of the year:", total)