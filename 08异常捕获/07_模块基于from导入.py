"""
from 模块名 Import 功能[as 别名]
用的时候:
功能名
就可以直接用了
不需要 模块.功能
"""

# 需求还是用random模块的randint生成随机数
# import random as r
# r.randint()

from random import randint # 仅导入了random模块的randint函数其他的没导入

c = randint(1,10)

print(c)

from random import randint,choice # 导入了random模块的2个功能
randint(1,10)
choice(range(1,10))

# 不推荐这种写法，可读性太差
from random import *  # 导入random内部的全部功能
