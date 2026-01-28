"""
写函数的时候:
- 形式参数,可以接受函数传入
- 实际参数，真的可以传入一个函数

这种写法称之为函数式编程，核心思想是：传入的是计算逻辑
"""
def func(func1):
    result = func1(1,2)
    print(f"相加的结果是:{result}")

def func1(a,b):
    return a+b

func(func1)