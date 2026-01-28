# 单引号写法
from setuptools.command.bdist_egg import safety_flags

name = '周杰伦'
print(name)

# 双引号写法 python标准写法
name = "周杰伦"
print(name)

# 三引号写法 如何没有变量接收，""""""作为多行注释存在
# 如果有变量接收值，就是字符串
name = """周杰伦"""
print(name)
print("-------------------")

# 扩展 转移字符(\) 转移含义
# 某些字符有特使功能，如" 2个成对表示字符串 " 有特殊功能
# 转义字符的作用
# 1.有特殊功能，被转义字符后，将没有特殊功能
# 2.没有特殊功能，被转义字符后，将有特殊功能
address1 = "\"深圳\""  # \转义字符后的内容没有特殊功能所以输出"深圳"
address2 = "\"深圳\n挖\"" # \n 给n提供特殊功能（换行 newline）
print(address1)
print(address2)
print("-------------------")

# 字符串加号拼接
print("123"+"456")
print("-------------------")

name = "周杰伦"
age = 26
height = 175
# 组装信息到info变量中，信息格式是：我是XXX,今年XX岁，身高XX
info = "我是" + name + ",今年"  + str(age) + "岁," + "身高" + str(height) + "厘米" #字符串无法和整数拼接所以用str
print(info)

# 字符串乘以数字，可以做到将字符串复制多少份前后拼接到一起
print("---"*5)

# 通过print语句输出：我是XXX,钱包有XX元，但是今天发了工资xxx元，目前钱包有xxx元
money = 100
name = "周杰伦"
salary = 500
print("我是"+ name + ",钱包有" + str(money) +
      ",但是今天发了工资" + str(salary) +
      "，目前钱包有" +str(money+salary) +"元")

