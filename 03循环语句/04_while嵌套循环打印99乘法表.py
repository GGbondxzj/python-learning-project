
num = 1   # 外层循环因子
num1 = 1  # 内层循环因子
while num < 10: # 基于外层循环因子条件
    while num1 <= num: # 基于内层循环因子条件
        result = num * num1
        print(f"{num}*{num1}={result}",end='\t')
        num1 += 1  # 内层循环因子更新
    print()  # 换行
    num += 1  # 外层循环因子更新
    num1 = 1
