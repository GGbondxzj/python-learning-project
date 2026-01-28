# while循环
from operator import index

list = [1,2,3,4,5]
index = 0
while index < len(list): # 控制因子
    print(list[index])
    index += 1   #因子跟新

for i in list:
    print(i)