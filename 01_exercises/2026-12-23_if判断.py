'''
# 输入两个整数，输出它们的和与整除结果
a = int(input("请输入第一个整数："))
b = int(input("请输入第二个整数："))

if b != 0:
    print(f"{a} + {b} = {a + b}")
    print(f"{a} // {b} = {a // b}")
else:
    print("第二个数不能为0")
'''

'''
#比较运算符
a = 10
b = 3

print(a == b)   # 等于，注意是两个等号
print(a != b)   # 不等于
print(a > b)    # 大于
print(a < b)    # 小于
print(a >= b)   # 大于等于
print(a <= b)   # 小于等于    
'''
'''
# if / elif / else 多分支
score = int(input("请输入分数："))

if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 60:
    print("及格")
else:
    print("不及格")
'''

'''
# 逻辑运算符示例
x = int(input("请输入一个整数 x："))
if x >= 0 and x <= 100:
    print("x 在 0 到 100 之间")

if x < 0 or x > 100:
    print("x 超出范围")

if not (x == 0):
    print("x 不是 0")
'''


# 判断奇偶 判断成年 判断正数/负数/零
x = int(input("请输入一个整数："))
if x % 2 == 0:
    print(f"{x} 是偶数")   
else:
    print(f"{x} 是奇数")

if x >= 18:
    print(f"{x} 是成年人")  
else:
    print(f"{x} 不是成年人")  
if x > 0:
    print(f"{x} 是正数")   
elif x < 0:
    print(f"{x} 是负数")
else:
    print(f"{x} 是零")
    
    
      
