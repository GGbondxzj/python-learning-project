"""
演示面向对象类中的成员方法定义和使用
"""


# 定义一个带有成员方法的类
class Student:
    name = None   # 成员变量

    def say_hi(self):  # 成员方法
        print(f"大家好呀，我是{self.name},请多多关照")

    def say_hi2(self,msg):
        print(f"大家好呀，我是{self.name},{msg}")

# 构建对象 对象=类名称()
stu_1 = Student()
stu_1.name = ("林军杰")

stu_2 = Student()
stu_2.name = ("周杰伦")

# 使用对象
stu_1.say_hi2("哎呦不错哦")
stu_2.say_hi2("你好机车呀")