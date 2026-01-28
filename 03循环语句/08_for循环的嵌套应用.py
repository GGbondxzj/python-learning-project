"""
需求：每天都去表白 共100天
每次表白送10个话 说1句我喜欢你
"""
"""
for i in range(1,101):
    print(f"今天是表白的第{i}天")
    for d in range(1,11):
        if d == 10:
          print(f"表白送{d}朵玫瑰花")

    print("我喜欢你")

# 外层是for循环 内层是while循环
for i in range(1,101):
    print(f"今天是表白的第{i}天")
    d=1
    while d<11:
        d+=1
        if d == 10:
          print(f"表白送{d}朵玫瑰")
    print("我喜欢你")
"""

# 九九乘法表
col = 1
row = 1
for i in range(1,10):
    col=1
    for i in range(row):
        print(f"{col}*{row}={col * row}", end="\t")
        if col < row:
            col += 1
    print( )
    row += 1

# 精简版
for row in range(1,10):
    for col in range(1,row+1):
        print(f"{col}*{row}={col * row}", end="\t")
    print( )
