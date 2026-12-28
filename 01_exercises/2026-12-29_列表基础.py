'''
nums = [10, 20, 30]

print(nums[0])     # 10
print(nums[-1])    # 30
print(len(nums))   # 3

nums[1] = 99
nums.append(40)

print(nums)        # [10, 99, 30, 40]

for x in nums:
    print(x, end=' ')
print()
'''

# 创建列表 [10, 20, 30, 40]，输出：
# 第一个元素、最后一个元素、长度；
# 把第二个元素改成 99；
# 在末尾追加 50；
# 遍历输出所有元素。

nums = [10, 20, 30, 40]
print(nums[0])     # 输出第一个元素
print(nums[-1])    # 输出最后一个元素
print(len(nums))   # 输出长度

nums[1] = 99
nums.append(50)

print(nums)        # [10, 99, 30, 40, 50]

for x in nums:
    print(x, end=' ')
print()

# 用 for 循环输入 5 个整数，存入列表；
# 输出列表、总和、平均值。

nums = []
for i in range(5):
    num = int(input("请输入一个整数: "))
    nums.append(num)

print(nums)
print("总和:", sum(nums))
print("平均值:", sum(nums) / len(nums))

# 在上面 5 个数的列表中找出最大值，不用 max()，用循环比较。
max_num = nums[0]
for n in nums:
    if n > max_num:
        max_num = n
print("最大值:", max_num)