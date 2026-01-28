"""
def fun(x,y):

     函数说明
     :param x :形参x的说明
     :param y :形参y的说明
     :return: 返回值的说明
     函数体
     return 返回值

"""

# 实现两数相加的函数
def add(a,b):
    """
    :param a: 第一个相加的数字参数
    :param b: 第二个相加的数字参数
    :return: 返回两者相加的值
    """
    result=a+b  # 函数体
    return result  # 返回值

a=int(input(f"请输入你要计算的第一个数字:"))
b=int(input(f"请输入你要计算的第二个数字:"))
print(f"计算的结果是{add(a,b)}")