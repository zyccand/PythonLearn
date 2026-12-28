import random
secret = random.randint(1, 100)
print("我想了一个1到100之间的整数，你来猜猜看吧！")
#print("提示:答案是", secret)  
# 这行代码是为了方便调试，实际游戏中可以注释掉
print("提示:按 “0” 退出游戏")
times = 7
print(f"提示：最多猜 {times} 次，超过 {times} 次游戏结束")   
count = 0
while True:
    guess = int(input("猜一个数："))
    if guess == 0:
        print("游戏结束")
        break
    count += 1
    if guess == secret:
        print("猜对了")
        print(f"你总共猜了 {count} 次")
        break
    elif guess > secret:
        print("大了")
    else:
      print("小了")
    if count >= times:
        print(f"机会用完了，正确答案是 {secret}。")
        break

    