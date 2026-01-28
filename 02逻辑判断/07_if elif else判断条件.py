"""
if 条件：
   。。。
elif 条件：
   。。。
elif 条件：
   。。。
。。。
else:
   。。。
"""

height = int(input("请输入你的身高："))
vip_level = int(input("请输入你的VIP级别"))
day = int(input("今天几号："))
# 如果升高小于120免费、或者VIP级别大于3免费、或者今天1号免费、否则收费
if height >= 120:
    print("免费游玩")
elif vip_level > 3:
    print("免费游玩")
elif day == 1:
    print("免费游玩")
else:
    print("清缴费10元游玩")
print("祝您游玩愉快")