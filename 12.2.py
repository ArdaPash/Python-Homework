data = [1, 2, 3, 4, 5]
k = int(input("Rotate by: "))
if len(data) > 0:
  k = k % len(data)
  rotated = data[k:] + data[:k]
else:
  rotated = []
print(rotated)
print('Original:', data)