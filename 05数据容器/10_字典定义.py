"""
语法
{元素，元素。。。。。。。}
元素必须是： key：value 称之为键值对
key 可以是任意类型
value 可以是任意类型

无法使用下标，可以用key找对应的value
就像生活中查字典
"""
my_dict = {
    1: 'one',
    2: 'two',
    3: 'three'
}
print(my_dict)  # 打印字典  {1: 'one', 2: 'two', 3: 'three'}
print(type(my_dict))  # 打印自动类型  <class 'dict'>
# 访问元素的语法： 字典变量[key]
print(my_dict[1])   # 寻找字典key1对应的value值 one
