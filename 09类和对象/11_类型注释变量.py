
"""
演示变量的类型注解
"""

# 基础数据类型注解
var_1: int = 1
var_2: str = "Hello"
var_3: bool = False

# 类对象类型注解
class Student:
    pass

stu: Student = Student()

# 基础容器类型注解
my_list: list = [1, 2, 3]
my_tuple: tuple = (1, 2, 3)
my_dict: dict = {"a": 1, "b": 2, "c": 3}

# 容器类型详细注解
my_list: list[int] = [1, 2, 3]
my_tuple: tuple[int,str,bool] = (1, "itheima", True)
my_dict: dict[str,int] = {"a": 1}


# 在注释中进行类型注解
var_1 = 1     # type: int
var_2 = "Hello" # type: str
var_3 = False   # type: bool
