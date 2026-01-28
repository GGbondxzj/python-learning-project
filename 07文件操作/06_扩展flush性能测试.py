import  time

s = time.time()
f = open("C:/Users/xiong/Desktop/word.txt","w",encoding="utf-8")

for i in range(10000000):
    f.write(str(i))
    f.flush()   # 带这句话性能急剧下降
e = time.time()
print(time.time()-s)

s = time.time()
for i in range(10000000):
    f.write(str(i))
e = time.time()
print(time.time()-s)