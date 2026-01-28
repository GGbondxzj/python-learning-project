"""
import 和 from 语句中
.是用来区分层级的
"""


"""import my_package.model1
import my_package.model2
# import compute.time
# import show.time

my_package.model1.hi()

my_package.model2.haha()


from my_package import model1
model1.hi()

from my_package import model2
model2.haha()"""

# 在包里面的_init_.py中 __all__内置变量默认是None 所以在import *中不能使用需要定义
#from my_package import *
from my_package import hi
hi()