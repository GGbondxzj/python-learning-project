# list 字面量写法
[1,2,3,4,5,6,7,8,9]

# list变量承接数据
lst = [1,2,3,4,5,6,7,8,9]
print(lst)

list1 =["a","b","c"]
print(list1)

list2 = [1,2,3,"a","b","c"]
print(list2)

# 嵌套列表
list3 = [ [1,2,3] , ["a","b","c"] ]
print(list3)
print(type(list3))

list4 = [ ]
name = "itheima"
for i in name:
    list4.append(i)
print(list4)