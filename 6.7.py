arrive = int(input("Arrival hour: "))
leave = int(input("Departure hour: "))
resident = input("Resident card (yes/no): ")

if arrive < 0 or arrive > 23 or leave < 0 or leave > 23:
    print("Invalid hour")

elif leave < arrive:
    print("Invalid: departure before arrival")

else:
    hours = leave - arrive
    paid_hours = max(0, hours - 1)

    if paid_hours <= 4:
        total = paid_hours * 100
    else:
        total = 400 + (paid_hours - 4) * 150

    total = total * 0.5 if resident == "yes" else total

    print("Paid hours:", paid_hours)
    print("Total:", total)