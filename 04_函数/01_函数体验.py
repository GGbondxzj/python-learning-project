# len()是python的内置函数
# 是提前写好的、可以重复使用、实现特定功能的代码段
name = "itheima"
print(f"name字符长度为:{len(name)}")

def my_len(data):
    length = 0
    for i in data:
        length = length + 1
    return length
# 不用内置函数
print(f"name字符长度为:{my_len(name)}")
