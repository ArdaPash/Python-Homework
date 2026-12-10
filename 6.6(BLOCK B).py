# TASK 6 — TAXI FARE

distance = float(input("Enter distance: "))
hour = int(input("Enter hour: "))

if distance < 0:
    print("Invalid distance")
elif hour < 0 or hour > 23:
    print("Invalid hour")
else:
    fare = 100 + distance * 20

    if hour >= 22 or hour <= 5:
        fare = fare * 1.5

    if fare < 150:
        fare = 150

    print("Taxi fare:", fare)


# TASK 7 — SPEEDING FINE

speed = int(input("Enter speed: "))
limit = int(input("Enter speed limit: "))

if speed < 0 or limit <= 0:
    print("Invalid input")
elif speed <= limit:
    print("No fine")
elif speed - limit <= 20:
    print("Fine: 500")
elif speed - limit <= 40:
    print("Fine: 1500")
else:
    print("Fine: 5000")
    print("Licence suspended")


# TASK 8 — QUADRANT FINDER

x = float(input("Enter x: "))
y = float(input("Enter y: "))

if x == 0 and y == 0:
    print("Origin")
elif x == 0:
    print("Y-axis")
elif y == 0:
    print("X-axis")
elif x > 0 and y > 0:
    print("Quadrant I")
elif x < 0 and y > 0:
    print("Quadrant II")
elif x < 0 and y < 0:
    print("Quadrant III")
else:
    print("Quadrant IV")