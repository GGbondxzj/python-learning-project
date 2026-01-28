# 数字转字符串
t1 = str(123)
print(t1)
print(type(t1))

# 整数和浮点数互转
f1 = float(123)
print(f1)
print(type(f1)) # 整数转浮点数不会丢失精度

i1 = int(123.923)
print(i1)       # 浮点数转整数会丢失精度
print(type(i1))

#字符串转整数
i2 = int('123')
print(i2)
print(type(i2))

#字符串转浮点数
f2 = float('123')
print(f2)
print(type(f2))

print(bool(None))