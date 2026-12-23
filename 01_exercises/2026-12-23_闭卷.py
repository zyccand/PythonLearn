# 输入一个整数，判断奇偶
x = int(input("请输入一个整数："))
if x % 2 == 0:
    print(f"{x} 是偶数") 
elif x % 2 == 1:
    print(f"{x} 是奇数") 
else:
    print(f"{x} 不是整数")
    