"""
集合可以修改，有一些操作方法
"""

my_set = {1,2,3,4,5,1,2,3,4,5}

# add,向集合添加一个元素
my_set.add("c")
print(my_set) # {1, 2, 3, 4, 5, 'c'}

# remove,集合移除指定元素
my_set.remove(1)
print(my_set)  # {2, 3, 4, 5, 'c'}

# 集合.pop(),随机取出一个元素返回，此元素在集合内被删除
print(my_set.pop())
print(my_set)

# 集合.clear 清空集合
my_set.clear()
print(my_set)   # set() 空集合

my_set = {1,2,3,4,5,1,2,3,4,5}
my_set1 = {1,2,3,"c","b"}
# 取出2个集合的差集
# 语法: 集合1.difference(集合2),取出集合1和集合2的差集（集合1有而集合2没有的）
set3 = my_set.difference(my_set1)
set4 = my_set1.difference(my_set)
print(set3) # {4, 5}
print(set4) # {"c","b"}


my_set = {1,2,3,4,5,1,2,3,4,5,6}
my_set1 = {1,2,3,"c","b"}
# 取出2个集合的差集消除
# 语法: 集合1.set.difference_update(集合2) 删除和set2相同的元素
my_set.difference_update(my_set1)
my_set1.difference_update(my_set)
print(my_set)  # {4, 5, 6}
print(my_set1) # {1, 2, 3, 'c', 'b'}

# 2个集合的并集，合并
# set1.union(set2) 2个集合合并为1个
my_set = {1,2,3,4,5,1,2,3,4,5,6}
my_set1 = {1,2,3,"c","b"}

set3 = my_set.union(my_set1)
print(set3)  # {1, 2, 3, 4, 5, 6, 'b', 'c'}

# 查看集合长度 len(集合)
my_set = {1,2,3,4,5,1,2,3,4,5,6}
print(len(my_set))  # 6

# 遍历结合 只可以用for，因为不支持下标
for i in my_set:
    print(i)
