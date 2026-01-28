"""
文件操作的3大步
1、打开
2、读取或写入
3、关闭
"""
# 相对路径写法，在文件所在的文件夹内寻找
# f = open("mima.txt","r",encoding="utf-8")

# 绝对路径写法 在指定的路径中寻找
f1 = open("C:/Users/xiong/Desktop/mima.txt","r",encoding="utf-8")

# read读取文件为字符串
content = f1.read()
print(content)
print(type(content))
f1.close()
print("***"*50)

# read读取前3个字符
f1 = open("C:/Users/xiong/Desktop/mima.txt","r",encoding="utf-8")
content1 = f1.read(3)
print(content1)
f1.close()
print("***"*50)

# readlines读取文件为列表
f1 = open("C:/Users/xiong/Desktop/mima.txt","r",encoding="utf-8")
content2 = f1.readlines()
print(content2)
print(type(content2))
f1.close()
print("***"*50)

# readline逐行读取文件为列表
f1 = open("C:/Users/xiong/Desktop/mima.txt","r",encoding="utf-8")
print(f1.readline())
print(f1.readline())
print(f1.readline())
print(f1.readline())
f1.close()