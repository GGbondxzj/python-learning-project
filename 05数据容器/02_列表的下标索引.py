"""
语法：
列表[下标索引值]
"""
# 正向从0开始
name_list = ["周杰伦","林俊杰","蔡依林"]
i=0
for name in name_list:
    print(name_list[i])
    i=i+1

# 反向下标 从右到左 -1、-2、-3递减
lst = [1,2,3,4,5,6,7,8,9]
print(lst[-1])
print(lst[-2])
print(lst[-3])

# 两层嵌套列表 取值
list1 = [[1,2,3],[4,5,6],[7,8,9]]
print(list1[1][1])

# 三层嵌套列表 取值
list2 = [[[1,2,3],[4,5,6]],[[7,8,9]]]
print(list2[1][0][1])