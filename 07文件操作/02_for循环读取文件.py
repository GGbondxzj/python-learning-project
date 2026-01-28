# 方式1
f = open("C:/Users/xiong/Desktop/mima.txt","r",encoding="utf-8")

for line in f:
     print(line.strip())

f.close()

# 方式2
for line in open("C:/Users/xiong/Desktop/mima.txt","r",encoding="utf-8"):
    print(line.strip())
f.close()
# 这个方式3个步骤都集成了
# open是打开文件，for循环读取行  for循环结束后会自动close