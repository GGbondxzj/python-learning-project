# 字典的常用操作

stu_source = {
    "周杰伦":1,
    "林俊杰":2,
    "丽丽":3
}
# 新增元素
# 语法:字典[key] = value,结果:字典被修改,新增了元素
stu_source["蔡依林"]=4
print(stu_source)  # {'周杰伦': 1, '林俊杰': 2, '丽丽': 3, '蔡依林': 4}

# 更新元素
# 语法:字典[key] = value,结果:字典被修改,元素被更新
stu_source["林俊杰"]=10
print(stu_source)  # {'周杰伦': 1, '林俊杰': 10, '丽丽': 3, '蔡依林': 4}

# 删除元素
# 语法:字典.pop(key),结果:获得指定key的value，同时字典被修改，指定key的数据被删除
stu_source.pop("周杰伦")
print(stu_source)  # {'林俊杰': 10, '丽丽': 3, '蔡依林': 4}

# 清空自动
# 语法：字典.clear(),结果:字典被修改，元素被清空
stu_source.clear()
print(stu_source) # {}

stu_source = {
    "周杰伦":80,
    "林俊杰":90,
    "丽丽":10
}
# 获取全部的key
# 语法:字典.keys(),结果:得到字典中的全部key
key = stu_source.keys()
print(key) # dict_keys(['周杰伦', '林俊杰', '丽丽'])

# 遍历字典 不支持while循环
# 语法：for key in 字典.keys()
for key in stu_source:
    print(f"学生:{key},成绩:{stu_source[key]}")
"""
print结果：
学生:周杰伦,成绩:80
学生:林俊杰,成绩:90
学生:丽丽,成绩:10
"""

# 获取字典的长度
print(len(stu_source))   # 3