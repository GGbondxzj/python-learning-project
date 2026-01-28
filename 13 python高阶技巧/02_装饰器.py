"""
演示装饰器额写法
"""

# 装饰器的一般写法(闭包)
def sleep():
    import random
    import time
    print("睡觉中")
    time.sleep(random.randint(1,10))

def outer(func):

    def inner():
        print("我要睡觉了")
        func()
        print("我起来了")
    return inner

fn = outer(sleep)
fn()

# 装饰器的快捷写法(语法糖)
def outer(func):
    def inner():
        print("我要睡觉了")
        func()
        print("我起来了")

    return inner

@outer
def sleep():
    import random
    import time
    print("睡觉中")
    time.sleep(random.randint(1,10))

sleep()
