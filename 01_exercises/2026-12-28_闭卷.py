# 用 for 循环输出 1 到 5，并求和
total = 0
for i in range(1, 6):
    print(i, end=" ")
    total += i
print(f"\n总和为: {total}")