# 输入分数，判断合法范围并输出 A/B/C/D/E
x = int(input("请输入一个整数："))
if x >= 0 and x <= 100:
    if x >= 90:
        print("A")
    elif x >= 80:
        print("B")
    elif x >= 70:
        print("C")
    elif x >= 60:
        print("D")
    elif x < 60:
        print("E")
    else:
        print("分数必须在 0 到 100 之间")   
        
