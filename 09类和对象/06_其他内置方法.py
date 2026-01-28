# __str__魔术方法
class Student:
    name = None
    age = None
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"Student类对象,name:{self.name},age:{self.age}"


stu = Student("周杰伦",31)
print(stu)   # 未使用__str__ 输出 <__main__.Student object at 0x000001A199028590>
print(str(stu)) # 未使用__str__ 输出 <__main__.Student object at 0x000001A199028590>


# __lt__魔术方法
class Student:
    name = None
    age = None
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def __lt__(self,other):
        return self.age < other.age

stu1 = Student("周杰伦",31)
stu2 = Student("林军杰",34)

print(stu1<stu2)
print(stu1>stu2)

# __le__魔术方法
class Student:
    name = None
    age = None
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def __le__(self,other):
        return self.age <= other.age

stu1 = Student("周杰伦",31)
stu2 = Student("林军杰",34)

print(stu1<=stu2)
print(stu1>=stu2)
# 输出结果 True
# 输出结果 False

# __eq__魔术方法
class Student:
    name = None
    age = None
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def __eq__(self,other):
        return self.age == other.age

stu1 = Student("周杰伦",34)
stu2 = Student("林军杰",34)

print(stu1==stu2)
