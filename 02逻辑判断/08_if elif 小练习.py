import random

num = random.randint(1,10)
if int(input("请输入第一次猜想的数字:")) == num:
    print(f"一次就猜对啦厉害,我想的是{num}")
elif int(input("不对再猜一次：")) == num:
    print(f"第二次猜对啦,我想的是{num}")
elif int(input("不对再猜最后一次：")) == num:
    print(f"猜对啦,我想的是{num}")
else:
    print(f"Sorry，全部猜错了，我想的是{num}")