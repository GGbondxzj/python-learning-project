"""
演示python正则表达式re模块的3个基础匹配方法
"""

import re

s = 'ipython itheima python python'

# match从头匹配
result = re.match('python',s)
print(result)

# search从前向后去匹配
result = re.search('python',s)
print(result)

# findall找到所有符合字符串条件的数据匹配
result = re.findall('python',s)
print(result)