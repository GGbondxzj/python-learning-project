from sys import flags
"""
num = 1
sum = 0
while num <101:
    sum += num
    num +=1
print(sum)
"""



import random
random_num = random.randint(1,20)
flag1 = True
while flag1:
    my_num = int(input(f"请输入你猜的数字:"))
    if my_num == random_num:
        flag1 = False
        print("你猜对了")
    else:
        if my_num > random_num:
            print("你猜大了")
            flag1 = True
        else:
            print("你猜小了")
            flag1 = True