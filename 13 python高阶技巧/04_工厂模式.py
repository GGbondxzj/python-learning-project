"""
演示设计模式之工厂模式
"""
from multiprocessing.pool import worker


class Person:
    pass

class Worker(Person):
    pass

class Student(Person):
    pass

class Teacher(Person):
    pass


class PersionFactory:
    def get_persion(self,p_type):
        if p_type == '#':
            return Worker()
        elif p_type == 's':
            return Student()
        else:
            return Teacher()

pf = PersionFactory()
worker = pf.get_persion('#')
student = pf.get_persion('s')
teacher = pf.get_persion('t')