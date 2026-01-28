# 字符串的下标操作，支持下标正向反向都支持
from dataclasses import replace

s = "itheima哈哈666"
print(s[7])
print(s[-2])

"""
# 字符串不可修改
s[-1] = "a"
print(s)

"""


# 查找字符串的变量的下标
s = "itheima哈哈666"
print(s.index("666"))

# 字符串的替换
# 将字符串内的字符替换成新的 不是修改字符串
s = "itheima哈哈666"
s = s.replace("itheima","哈哈")
print(s)


# split(分隔符)可以按指定分隔符，将字符串分隔出多份，存入一个新list内
s = "1|2|3|4|5|6|7|8|9|10"
lst = s.split("|")
print(s)         # 字符串不可改
print(lst)


# strip() 去除字符串的前后空格和回车符
s = "   \nitheima666\n "
s2 = s.strip()
print(s2)


# 统计字符串中有多少个a
# count(字符串) 统计字符串内有多个指定的子cuan
s = "itheima666 1  1 1 1 1 "
num = s.count("1")
print(num)

# 统计字符串长度
# len(字符串)
s = "ajjsldkj1"
num = len(s)
print(num)

# 字符串的遍历
str = "123456"
i=0
while i < len(str):
    print(str[i])
    i += 1

for i in str:
    print(i)