"""
# input输入函数
print("你是谁？")
name = input()
print("你的名字是：%s" % name)

直接使用input 提示信息
name = input("请告诉我你是谁？")
print(name)

# 无论输入什么，都是字符串
var = input("请输入信息")
print(f"你输入的是：{var}，类型是{type(var)}")
"""


# 通过嵌套函数实现整数
var = int(input("请输入信息"))
print(f"你输入的是：{var}，类型是{type(var)}")