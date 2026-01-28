# 第一种用法返回值
def say_hello():
    print("我是渣渣辉")

x = say_hello()  # 结果None，表示什么都没有
print(x)         # 类型NoneType：仅有一个字面量None

# 第二种用法if判断
if not None:     # 在if判断中，None表示False
    print("lalala")

# 第三种用法变量初始化赋值

age = None
for i in range(5):
    age = int(input("你的年龄是:"))
    print(f"age:{age}")


