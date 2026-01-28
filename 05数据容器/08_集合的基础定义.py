"""
符号: {}
"""

# 字面量
{1,3,5,"哈哈",True,3,5}

# 变量
st = {1,3,5,"哈哈",True,3,5} # 去重

# 空集合
st1 = set( )
print(st,type(st))
print(st1,type(st1))

# 去重且无需
st2 = {"bb","cc","dd","bb"}
print(st2,type(st2))

# 下标访问无法使用
# print(st2[2])