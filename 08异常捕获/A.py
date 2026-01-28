
def say_hi():
    print("Hello World")


def wangwang():
    print("汪汪")

def add(x,y):
    return x+y


name = "周杰伦"
age = 11
height = 175.11

# 如果本文件直接执行，则内置变量_name_会被赋值为:"_main_"
# 如果本文件被import或from导入,则内置变量_name_会被赋值为:文件名称
# _name_是python内置变量，任何代码文件都有
# 我们可以通过读取这个变量的值.从而确定这个代码文件是被人导入了 还是被作为程序执行了
if __name__ == '__main__':
    wangwang()


