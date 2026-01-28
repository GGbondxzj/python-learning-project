"""
# 局部变量
def func():
    num = 100
    print(f"内部输入:{num}")

func()
# 当函数执行完成后，临时变量(局部变量)num已经不存在了
#print(f"外部输出:{num}")  # 在print语句执行的这个地方，num已经不存在了


"""

# 全局变量
num = 100

def funa():
    print(f"funa输入:{num}")

def funb():
    print(f"funb输入:{num}")

funa()
funb()
print(f"外部输出:{num}")

#  函数内定义全部变量

def func():
    global num  # 在此函数内部使用的num是全局变量
    num = 200   # 这个num就是访问全局变量，修改他的值
    print(f"func输入:{num}")  # 此时访问的num是全局变量num
