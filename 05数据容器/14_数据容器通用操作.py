from pickle import TRUE

# 通用操作：遍历
# 通用操作：求元素个数 len(数据容器)

# 找出最大值
list1 = [1,3,5,7,9]
tuple1 = (1,3,5,7,9)
str1 = "itheimaz"
set1 = {1,3,5,7,9}
dict1 = {"w":11,"z":22,"a":33}

print(f"{list1},max:{max(list1)}")  # [1, 3, 5, 7, 9],max:9
print(f"{tuple1},max:{max(tuple1)}") # (1, 3, 5, 7, 9),max:9
print(f"{str1},max:{max(str1)}")  # itheima,max:t
print(f"{set1},max:{max(set1)}")  # {1, 3, 5, 7, 9},max:9
print(f"{dict1},max:{max(dict1)}")  # 字典找最大key{'王力宏': 1, '周杰伦': 2, '林俊杰': 3},max:王力宏

print("**"*50)
print(f"{list1},min:{min(list1)}") # [1, 3, 5, 7, 9],min:9
print(f"{tuple1},min:{min(tuple1)}") # (1, 3, 5, 7, 9),min:1
print(f"{str1},min:{min(str1)}") # itheima,min:a
print(f"{set1},min:{min(set1)}") # {1, 3, 5, 7, 9},min:1
print(f"{dict1},min:{min(dict1)}") # {'王力宏': 1, '周杰伦': 2, '林俊杰': 3},min:周杰伦

# 其他数据容器转成表
print("**"*50)
print(f"{list1}")
print(f"{tuple1} 转list: {list(tuple1)}")  # tuple转list 元组转列表
print(f"{str1}转list:{list(str1)}")  # str转list 字符串转列表
print(f"{set1}转list:{list(set1)}")  # set转list 集合转列表
print(f"{dict1}转list:{list(dict1)}")  # dict转list 字典转列表 仅转key value丢失

# 其他数据容器转成元组
print("**"*50)
print(f"{tuple1}")
print(f"{list1} 转tuple: {tuple(list1)}")  # list转tuple list转元组
print(f"{str1}转tuple:{tuple(str1)}")  # str转tuple 字符串转元组
print(f"{set1}转tuple:{tuple(set1)}")  # set转tuple 集合转元组
print(f"{dict1}转tuple:{tuple(dict1)}")  # dict转tuple 字典转元组 仅转key value丢失


# 其他数据容器转成字符串
print("**"*50)
print(f"{str1}")
print(f"{list1} 转str: {str(list1)}")  # list转str 列表转字符串
print(f"{set1}转str:{str(set1)}")  # set转str  集合转字符串
print(f"{tuple1}转str:{str(tuple1)}")  # tuple转set 元组转字符串
print(f"{dict1}转str:{str(dict1)}")  # dict转set 字典转字符串

# 其他数据容器转成集合
print("**"*50)
print(f"{set1}")
print(f"{list1} 转tuple: {set(list1)}")  # list转set list转集合
print(f"{str1}转tuple:{set(str1)}")  # str转set 字符串转集合 去重删除重复i
print(f"{tuple1}转tuple:{set(tuple1)}")  # tuple转set 元组转集合
print(f"{dict1}转tuple:{set(dict1)}")  # dict转set 字典转集合 仅转key value丢失

# 其他数据容器转成字典  无法转换 因为没有key：value形式
print("**"*50)
print(f"{dict1}")


# 升序排序
list1 = [1,3,5,7,9]
tuple1 = (1,3,5,7,9)
str1 = "itheimaz"
set1 = {1,3,5,7,9}
dict1 = {"w":11,"z":22,"a":33}
print("**"*50)
print(f"{list1},排序后:{sorted(list1)}")  # 列表排序
print(f"{tuple1},排序后:{sorted(tuple1)}")  # 元组排序
print(f"{set1},排序后:{sorted(set1)}")  # 集合排序
print(f"{str1},排序后:{sorted(str1)}")  # 字符串排序
print(f"{dict1},排序后:{sorted(dict1)}")  # 字典排序

# 降序排序
list1 = [1,3,5,7,9]
tuple1 = (1,3,5,7,9)
str1 = "itheimaz"
set1 = {1,3,5,7,9}
dict1 = {"w":11,"z":22,"a":33}
print("**"*50)
print(f"{list1},降序排序后:{sorted(list1,reverse=TRUE)}")  # 列表排序
print(f"{tuple1},降序排序后:{sorted(tuple1,reverse=TRUE)}")  # 元组排序
print(f"{set1},降序排序后:{sorted(set1,reverse=TRUE)}")  # 集合排序
print(f"{str1},降序排序后:{sorted(str1,reverse=TRUE)}")  # 字符串排序
print(f"{dict1},降序排序后:{sorted(dict1,reverse=TRUE)}")  # 字典排序