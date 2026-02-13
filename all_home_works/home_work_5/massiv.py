import random

nums = []

for i in range(1, 100 + 1):
    nums.append(i)

# print(nums)
random_index = random.randint(1, 100)
print(nums[random_index])
