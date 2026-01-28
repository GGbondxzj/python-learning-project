"""
不关心具体是什么异常，反正有问题就捕获掉
"""

try:
    1/0
except Exception as e:
    print("出问题啦,问题是:",e)