# 给定 nums = [10, 20, 30, 40, 50]
# output前三个、最后两个、反转列表，并判断 30 是否在列表中
nums = [10, 20, 30, 40, 50]
print(nums[:3])
print(nums[-2:])
print(nums[::-1])
print(30 in nums)