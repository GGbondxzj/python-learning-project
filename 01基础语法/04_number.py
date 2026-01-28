'''
python3中有六种常见的数据类型
一、number 数字
二、string 字符串
三、list 列表
四、tuple 元组
五、sets 集合
六、dictionary 字典
'''

'''
number有四种类型

- int 整型

  int常被称为整型或者整数，整数是指正负整数，不带小数点的。整型的表示方法有四种：

  十进制（1.2.3等满十进1）、二进制（是以数字0b开头的）、八进制（表示以数据0o开头的）、十六进制（是以0x开头的）
'''
'''
print(66)
print(0b110)
print(0o52)
print(0x46)

print(bin(6))
print(oct(10))
print(hex(20))

print(int(12.44))

print(int('111')) 
'''

'''
number有四种类型

- float 浮点型
由整数部分和小数部分组成
11.112
16.6
123.456
'''
'''
print(12.345)
print(float(12))

print(float('12'))

print(type(12.0))
'''

'''
number有四种类型

- complex 复数
复数由整数部分和虚数部分组成的 可以用a+b或者complex(a,b)表示，复数的实部a和虚部b都是浮点型
python中复数用的比较少
'''

print(complex(5,6))