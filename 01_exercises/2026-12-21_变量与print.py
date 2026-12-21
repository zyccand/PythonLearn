'''
name = input("姓名：")
age = input("年龄：")
print(f"姓名：{name}, 年龄：{age}")
age_num = int(age)
print(f"明年你 {age_num + 1} 岁")

height = 1.75
is_student = True

print(name, age_num, height, is_student)
print(type(name), type(age_num), type(height), type(is_student))
'''

name = "张三"
age = 11
height = 1.8
print(f"姓名：{name}, 年龄：{age}, 身高：{height}")
print(f"明年年龄：{age + 1}, 明年身高：{height + 0.1:.1f}")
print(type(name), type(age), type(height))

