import time
# 自己写的
f = open("C:/Users/xiong/Desktop/word.txt","r",encoding="utf-8")
i = 0
for line in f.readlines():
    print(line.strip())
    if "itheima" in line:
        i = i + 1
print(f"出现itheima的次数是{i}个")
f.close()

# 课程写的
f = open("C:/Users/xiong/Desktop/word.txt","r",encoding="utf-8")
num = 0
for line in f.readlines():
    line = line.strip()
    for word in line.split(" "):  # 将单词进行切分
        print(word)
        if "itheima" == word:
            num+=1

f.close()
print(f"出现itheima的次数是{num}个")