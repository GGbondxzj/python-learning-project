# 算数数学运算
print("11+2=",11+2) # 加法
print("11-2=",11-2) # 减法
print("11*2=",11*2) # 乘法
print("11/2=",11/2) # 非整除法
print("11//2=",11//2) # 整除法
print("11%2=",11%2)   # 取余
print("11**2=",11**2) # 指数运算
print("-------------------")
# 赋值运算 表示先执行右侧得到结果后赋值给变量
age = 10
age = 10**2/2-40
print(age)
print("-------------------")
# 复合赋值运算 基础架构： ?=
# a ? = b 表示  a = a?b
# ?可以是任何数学运算符
money = 10
money += 10
print(money)  # money = money+10  = 10+10 = 20

money -= 10
print(money)  # money = money-10  = 20+10 = 10

money *= 10   # money = money*10  = 10*10 = 100
print(money)

money /= 10
print(money)  # money = money/10  = 100/10 = 10

money //= 2    # money = money//10  = 10//2 = 5
print(money)

money **= 2     # money = money * money  = 5 * 5 = 25
print(money)

money %= 2     # money = money % 2= 25 % 2 = 1
print(money)

print("-------------------")