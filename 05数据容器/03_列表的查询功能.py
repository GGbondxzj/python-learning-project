"""
列表本质上是一个类，内部提供了很多内置函数
这些内置函数的使用，在语法上比较特殊需要写为

列表变量.内置函数()
"""
# 查找元素列表的下标志
name_list = ["周杰伦","林俊杰","蔡依林"]
print(name_list.index("蔡依林"))


# 快捷操作  确定某个元素是否在列表内
# 元素 in 列表变量
print("蔡依林" in name_list)


# 修改指定下标的元素值
list = [1,2,3,4,5]
list[0]= 5
print(list)

# 在列表内插入元素
# 语法：列表.insert(下标,元素)
list = [1,2,3,4,5]
list.insert(1,5)
print(list)

# 追加元素
# 语法：列表.append(元素)，将指定元素，追加到列表的尾部
list = [1,2,3,4,5]
list1 = [6,7,8,9,10]
for i in list:
    list1.append(i)
print(list1)

# 追加一批元素
# 语法：列表.extend(其他数据容器)
list = [1,2,3,4,5]
list1 = [6,7,8,9,10]
list.extend(list1)
print(list)


#- 删除元素
# 方式1 del 列表[下标]
lst = [1,2,3,4,5]
del lst[0]
print(lst)
# 方式2  列表.pop[下标]
lst = [1,2,3,4,5]
a=lst.pop(0)
print(a)
print(lst)

# 删除某元素在列表中的第一个匹配项
lst = [1,2,3,4,5]
lst.remove(3)
print(lst)

# 清空列表内容
# 方式 1
lst = [1,2,3,4,5]
lst.clear()
print(lst)

# 方式 2
lst = [1,2,3,4,5]
lst = []
print(lst)

# 统计列表内某个元素的个数
# 语法：列表.count(元素)
lst = [1,2,3,4,5,1,1,1,1,1]
print(lst.count(1))


# 统计列表内元素总共的个数
# 语法：len(列表)
lst = [1,2,3,4,5,1,1,1,1,1]
print(len(lst))