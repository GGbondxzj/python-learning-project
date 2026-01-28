"""
声明一个函数，接受用户姓名和年龄,以及以不定长方式接受爱好，和以不定长字典形式接受用户
穿输入任意其他信息
"""

def func(name,age,*args,**kwargs):
    print(f"我是{name},年龄{age}岁,我的爱好有:",end="")
    for i in args:
        print(i,end=" ")
    print()
    print("我的其他信息:",end=" ")
    for key in kwargs:
        print(f"{key}:{kwargs[key]}",end="、")

func("熊忠健",24,"羽毛球","篮球","徒步","跑步"
     ,falvor_food="羊肉",falvor_color="blue"
     )