

def func(name,*xxx):
    """
    *是不定长参数的标记，表示收集全部参数到元组中

    """
    print(f"我们是{name},我们的成员有:")
    for i in xxx:
        print(i)
    print(type(xxx))

func("黑马天团","周杰伦","王力宏","林俊杰","张学友")
# 注意调用位置，因为周杰伦已经占用了name参数的位置，则最后的name=黑马天团，则无法找到对应的形参
# func("周杰伦","王力宏","林俊杰","张学友",name="黑马天团")


def func2(name,*xxx,age):
    """
    *是不定长参数的标记，表示收集全部参数到元组中

    """
    print(f"我们是{name},我们的成员有:")
    for i in xxx:
        print(i)
    print(type(xxx))
    print(f"我们的年龄是{age}")

func2("黑马天团","周杰伦","王力宏","林俊杰","张学友",age=24)

# 不定长参数字典接收
def func3(name,**kwargs):
    print(f"我们是{name},我们的成员有:{kwargs}")
    print(type(kwargs))
func3("黑马天团",id=1,age=24,location="heima")

# 定长和不定长参数字典接收
def func3(name,*args,**kwargs):
    print(f"我们是{name},字典收集:{kwargs},元组收集:{args}")
    print(type(kwargs))
func3("黑马天团",23,id=1,age=24,location="heima")