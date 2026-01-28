# 通过+号的方式进行拼接太麻烦，我们可以听过一下语法完成字符串和变量的快速拼接
from pyexpat.errors import messages

money = 100
name = "周杰伦"
salary = 500
print("我是%s"%name + ",钱包有%s" %money+
      ",但是今天发了工资%s" %salary +
      "，目前钱包有%s" %(money+salary)+"元")
messages1 = "我是%s,钱包有%d,但是今天发了工资%d，目前钱包有%d元" % (name,money,salary,money+salary)
print(messages1)
print("---"*5)
# 字符串的快速拼接 使用f_format方式格式化（字符串拼接）字符串
name1 = "林俊杰"
age = 40
height = 175.55
# 1.字符串之前写f标记，如f""
# 2. 变量用{}包起来即可
print(f"我是{name1},年龄是{age}，身高是{height}")

print("---"*5)
#f"{变量:精度}"
print(f"我是{name1},年龄是{age}，身高是{height:.1f}")
