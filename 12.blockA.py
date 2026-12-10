nums = []

for i in range(5):
    n = int(input("enter number: "))
    nums.append(n)

print("smallest: ", min(nums))
print("largest: ", max(nums))
print("sum: ", sum(nums))




nums = [3, -5, 7, -2, 9]

for i in range(len(nums)):
    if nums[i] < 0:
        nums[i] = 0

print(nums)




nums = [1, 2, 3, 4, 5]

reversed_nums = nums[::-1]

print(reversed_nums)
print(nums)