
# 序列的切片演示
my_list = [1,2,3,4,5,6,7,8,9]
new_list = my_list[0:4]  # 从下标0开始，到下标4（不含）结束，步长1
print(new_list)  # 结果 [1, 2, 3, 4]

my_tuple = (1,2,3,4,5)
new_tuple = my_tuple[:]   # 从头开始，到最后结束，步长1
print(new_tuple)   # 结果 (1, 2, 3, 4, 5)

mylist = [1,2,3,4,5]
new_list = mylist[::2]  # 从头开始到最后结束，步长2
print(new_list)      # 结果 [1, 3, 5]

my_str = "itheima"
new_str = my_str[:4:2]  # 从头开始到下标4 结束，步长2
print(new_str)         # 结果 ih

my_str = "12345"
new_str = my_str[::-1]  # 从头开始到结尾结束，步长-1(倒序)
print(new_str)         # 结果 54321

mylist = [1,2,3,4,5]
new_list = mylist[3:1:-1]  # 从下标3开始到下标1（不含）结束，步长-1(倒序)
print(new_list)      # 结果 [4, 3]

my_tuple = (1,2,3,4,5)
new_tuple = my_tuple[:1:-2]   # 从最后开始，到下标1（不含）结束，步长1
print(new_tuple)   # 结果 (5, 3)

my_tuple = (1,3,5,7,9,11,13,15,17)
new_tuple = my_tuple[-2::-3]
print(new_tuple)
