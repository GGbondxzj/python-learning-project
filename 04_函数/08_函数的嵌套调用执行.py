"""
嵌套调用的基本原则是：遇到函数就进入执行，执行玩出在回到最初的位置继续向下
def funb():
    print(22222)
    funa()
    print(33333)
例如 执行完222后，遇到函数则进入，将函数a执行wan再回来执行333
"""

def funa():
    print(11111)

def funb():
    print(22222)
    funa()
    print(33333)

def func():
    print(44444)
    funb()
    print(55555)

func()