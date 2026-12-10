balance = float(input("Starting balance: "))
deposit = float(input("Monthly deposit: "))
interest = float(input("Yearly interest %: "))
target = float(input("Target: "))

months = 0
monthly_interest = interest / 100 / 12

while balance < target:
    balance += deposit
    balance += balance * monthly_interest
    months += 1

print("Months:", months)
print("Final balance:", round(balance, 2))

n = int(input("Enter n: "))
steps = 0

while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1

    steps += 1

print("Steps:", steps)

password = "1234"
attempts = 0

while attempts < 5:
    entered = input("Password: ")

    if entered == password:
        print("Access granted")
        break

    attempts += 1
    print("Wrong password")

if attempts == 5:
    print("Locked out")