# 建列表 [1, 2, 3]，追加 4，遍历输出，并输出长度
lst = [1, 2, 3]
lst.append(4)
for item in lst:
    print(item, end=' ')
print()  # 换行
print(len(lst))

# 列表切片
nums = [10, 20, 30, 40, 50]

print(nums[1:4])    # [20, 30, 40]
print(nums[:3])     # [10, 20, 30]
print(nums[2:])     # [30, 40, 50]
print(nums[-2:])    # [40, 50]
print(nums[::2])    # [10, 30, 50]
print(nums[::-1])   # [50, 40, 30, 20, 10]

# 列表成员资格
nums = [10, 20, 30]
print(20 in nums)       # True
print(99 in nums)       # False
print(99 not in nums)   # True

# 列表遍历
nums = [10, 20, 30]
for i in range(len(nums)):
    print(i, nums[i])
nums = [30, 10, 20]

# 列表排序
nums.sort()
print(nums)              # [10, 20, 30]

nums.sort(reverse=True)
print(nums)              # [30, 20, 10]

# 列表排序（不改变原列表）
nums2 = [5, 1, 3]
new_nums = sorted(nums2)
print(nums2)             # [5, 1, 3]
print(new_nums)          # [1, 3, 5]


# 给定列表 scores = [88, 45, 92, 60, 73, 100, 55]
scores = [88, 45, 92, 60, 73, 100, 55]
# 1. 输出前 3 个；
print(scores[:3])
# 2. 输出最后 2 个；
print(scores[-2:])
# 3. 输出所有偶数位置的元素；
print(scores[::2])
# 4. 判断 100 是否在列表中；
print(100 in scores)
# 5. 输出反转后的列表。
print(scores[::-1])


# 给定 nums = [5, 2, 9, 1, 7]
nums = [5, 2, 9, 1, 7]
# 1. 按索引遍历，输出“索引: 值”；
for i in range(len(nums)):
    print(f"{i}: {nums[i]}")
# 2. 升序排序并输出；
nums.sort()
print(nums)
# 3. 降序排序并输出。
nums.sort(reverse=True)
print(nums)

# 给定 scores = [88, 45, 92, 60, 73, 100, 55]
scores = [88, 45, 92, 60, 73, 100, 55]
# 1. 筛出及格的成绩（>=60），存入新列表；
passing_scores = [score for score in scores if score >= 60]
# 2. 对及格成绩排序；
passing_scores.sort()
# 3. 输出及格人数和及格成绩列表。
print(f"及格人数: {len(passing_scores)}")
print(f"及格成绩: {passing_scores}")