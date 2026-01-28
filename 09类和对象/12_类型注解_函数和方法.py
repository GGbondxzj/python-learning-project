"""
演示对函数(方法)进行类型注解
"""


# 对形参进行类型注解
def add(a:int,b:int):
    return a+b

add(1,2)

# 对返回值进行类型注解

def func(data: list) -> list:
    return data

func(1)