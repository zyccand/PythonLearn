# 输入一个年份，判断是否闰年。
# 规则：能被4整除但不能被100整除，或能被400整除。

year = int(input("请输入一个年份："))
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} 是闰年")
else:
    print(f"{year} 不是闰年")

    