'''
**什么是变量？**

变量是指向各种类型值的名字，以后再用这个值的时候，查询引用名字即可，不用再写具体的名字，可以把证书，字符串，列表等赋值给变量，
在python中=是复制语句，可以吧任意数据类型值给变量。

变量的命名规则：

变量是由字幕数据和下划线组成，开头不能输入数字，变量命名最好见名字知道意思
'''

Hello='hello world'

print(Hello)
'''
Hello是创建的变量 =是赋值语句，hello world是变量值
'''


'''
print(value)
value变量必须赋值否则无意义报错
'''


a=666
a='123'
print(a)

'''
同一个变量可以多此赋值，但最后一个赋值输出
'''

a='xiong'
b=a
a='123'
print(a)
print(b)

import keyword
print(keyword.kwlist)

'''
输出关键字变量无法使用
['False', 'None', 'True', 'and', 'as', 'assert', 'async', 'await', 'break', 'class', 'continue', 'def',
 'del', 'elif', 'else', 'except', 'finally', 'for', 'from', 'global', 'if', 'import', 'in', 'is', 
 'lambda', 'nonlocal', 'not', 'or', 'pass', 'raise', 'return', 'try', 'while', 'with', 'yield']
'''


# 小练习
'''
在程序中定义变量钱包余额变量名money,初始余额50
计算在购买了冰淇淋和可乐后还剩余多少元 冰淇淋10  可乐5
'''
money = 50
icecream = 10
cola = 5
print("当前钱包余额：",money,"元")
print("购买了冰淇淋，花费：",icecream,"元")
print("购买了可乐，花费：",cola,"元")
print("最终，钱包剩余：",money-icecream-cola,"元")


