"""
演示类的构造方法
"""
# 演示使用构造方法对成员变量进行赋值
# 构造方法的名称: __init__
# 创建类和构造方法

class Student:
    name = None
    age = None
    tel = None
    def __init__(self,name,age,tel):
        self.name = name
        self.age = age
        self.tel = tel
        print("Student类创建了一个类对象")



# 创建对象
stu  = Student("周杰伦",18,"40082099999")

print(f"我是{stu.name},我今年{stu.age}岁了,我的电话{stu.tel}")
