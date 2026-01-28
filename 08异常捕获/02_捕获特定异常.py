"""
try:
   .....
except 异常类型 as 变量:
   处理代码
可以针对特定的异常做捕获,如果出现的异常是我们所写的，则捕获成功，如果不是则无法捕获
"""

# 捕获单个异常
try:
    1/0
except ZeroDivisionError as e: # 捕获的是ZeroDivisionError 其他的会捕获失败
    print("除0异常")
    print(e)

# 捕获多个异常
try:
    open("123.txt",'r')
except (ZeroDivisionError, FileNotFoundError) as e:
    print("有异常了，异常是:",e)

# 捕获多个异常同时区分
try:
    open("123.txt",'r')
except FileNotFoundError as e:
    print("有异常了，异常是:",e)
except IOError as e:
    print("IO异常:",e)
