# 浮点数精度
height = 1.8
print(f"{height + 0.1:.1f}")  # 预期 1.9

#输入两个整数，若第二个数为 0，提示“第二个数不能为0”，
# 否则输出商 a / b 和整除 a // b

x = int(input("请输入第一个整数："))
y = int(input("请输入第二个整数："))
if y == 0:
    print("第二个数不能为0")
else:
    print(f"{x} / {y} = {x / y}")
    print(f"{x} // {y} = {x // y}")

