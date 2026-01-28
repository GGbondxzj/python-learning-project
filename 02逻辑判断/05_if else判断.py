print("欢迎来到黑马儿童游乐场，儿童免费，成人收费。")
age = int(input("清输入你的年龄"))
if age >= 18:
    print("您已成年,游玩需要补票10元")
else:
    print("您未成年,可以免费游玩")
print("祝您游玩愉快")

money = int(input("请告诉我你还有多少钱"))
if money >= 10000:
    print("买电脑把")
else:
    print("洗洗睡把")

