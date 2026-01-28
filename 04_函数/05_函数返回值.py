"""
**函数的定义**

def  函数名(传入参数):
    函数体
    return  返回值
函数的特征  提前写好 可重复使用  针对特定功能
"""

# 实现两数相加的函数
def add(a,b):
    result=a+b
    return result

a=int(input(f"请输入你要计算的第一个数字:"))
b=int(input(f"请输入你要计算的第二个数字:"))
print(f"计算的结果是{add(a,b)}")
