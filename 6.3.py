hour = int(input("Enter hour: "))

if hour < 0 or hour > 23:
    print("Invalid hour")
elif hour >= 22 or hour <= 5:
    print("Night")
elif hour >= 6 and hour <= 11:
    print("Morning")
elif hour >= 12 and hour <= 17:
    print("Afternoon")
else:
    print("Evening")