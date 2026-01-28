# 需求： 身高大于120需要判断VIP级别大于3 可以免费，身高小于等于120 直接免费

"""
if int(input("请输入你的身高:")) > 120:
    print("你的身高大于120")
    if int(input("请输入你的VIP级别:")) > 3:
        print("你的VIP级别大于3,可以免费游玩")
    else:
        print("你的VIP级别小于3,需要补10元")
else:
    print("你的身高小于120免费游玩")
"""
"""
# 公司发礼物条件需要年龄在18-30岁之间 入职时间大于2年或级别大于3满足条件
age = int(input("请输入你年龄:"))
year = int(input("请输入你入职时间:"))
level = int(input("请输入你的级别:"))
if age > 18:
    print("你成年了")
    if age < 30:
        print("你年龄小于30岁")
        if year > 2:
            print("入职满两年,满足条件领取")
        elif level > 3:
            print("级别大于3,满足条件领取")
        else:
            print("但是你得入职时间不满足条件领取")
    else:
        print("你的年龄大于30不满足条件领取")
else:
    print("你未成年不满足条件领取")
"""
import random

num = random.randint(1,10)
cai = int(input("请输入你猜的数字:"))
if num == cai:
    print("你猜对了")
else:
    if num > cai:
        print("你猜的大了")
    else:
        print("你猜小了")
    cai2 = int(input("第二次请输入你猜的数字:"))
    if  num == cai2:
        print("你猜对了")
    else:
         if num > cai2:
            print("你猜的大了")
         else:
            print("你猜小了")

         cai3 = int(input("第三次请输入你猜的数字:"))
         if num == cai3:
             print("你猜对了")
         else:
             if num > cai3:
                 print("你猜的大了,最后即会用完了")
                 print(f"随机数是：{num}")
             else:
                 print("你猜小了，最后即会用完了")
                 print(f"随机数是：{num}")


