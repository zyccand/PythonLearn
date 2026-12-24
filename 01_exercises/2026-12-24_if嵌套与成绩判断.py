'''
# 输入一个整数，判断正数、负数或零
x = int(input("请输入一个整数："))
if x > 0:
    print(f"{x} 是正数")
elif x < 0:
    print(f"{x} 是负数")
else:
    print(f"{x} 是零")
'''

# 链式比较与 if 嵌套：  
score = int(input("请输入分数："))

if 0 <= score <= 100:
    if score >= 90:
        print("A")
    elif score >= 80:
        print("B")
    elif score >= 70:
        print("C")
    elif score >= 60:
        print("D")
    else:
        print("E")
else:
    print("分数必须在 0 到 100 之间")