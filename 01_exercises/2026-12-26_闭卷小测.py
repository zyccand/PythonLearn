# 输入三个整数，输出最大值。要求：不用 max()，自己用 if 判断。

x = int(input("请输入第一个整数："))
y = int(input("请输入第二个整数：")) 
z = int(input("请输入第三个整数："))

if x >=y and x>=z:
    print(f"{x} 是最大值")
elif y >= x and y >= z:
    print(f"{y} 是最大值")
else:
    print(f"{z} 是最大值")
