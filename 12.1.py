temps = [18, 22, 20, 17, 25]
above, total = 0, 0
for t in temps:
    total += t
    if t > 20:
        above += 1
print(temps[0], temps[-1])
print(above)
print(f"{total / len(temps):.1f}")
