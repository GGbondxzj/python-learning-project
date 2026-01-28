# 自己写
# 打开
fr = open("D:/bill.txt","r")
fw = open("D:/bill.txt.bak","w")

for line in fr.readlines():
    line = line.strip()
    for word in line.split(","):
        print(word)
        if "测试" == word:
            continue
    fw.write(line)
    fw.write("\n")

# close
fr.close()
fw.close()

# 课程写
fr = open("D:/bill.txt","r")
fw = open("D:/bill.txt.bak","w")

for line in fr.readlines():
    line = line.strip()
    if "测试" == line.split(",")[4]:
        continue
    fw.write(line)
    fw.write("\n")
# close
fr.close()
fw.close()

