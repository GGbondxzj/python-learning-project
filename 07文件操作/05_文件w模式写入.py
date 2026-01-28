
"""
mode:
- r 只读
- w 写入
   - 如果文件不存在则新建
   - 如果文件存在，则清空原有内容，写入新的内容
- a 追加
"""
# 方式1 文件不存在新建
# 打开
f = open("C:/Users/xiong/Desktop/hello word.txt","w",encoding="utf-8")

# 写入
f.write("hello world")
# 刷新
f.flush()
# 关闭
f.close()

# 方式2 文件已存在清空内容
# 打开
f = open("C:/Users/xiong/Desktop/word.txt","w",encoding="utf-8")

# 写入
f.write("hello world")
# 刷新
f.flush()
# 关闭 close之前会自动flush刷新
f.close()

# 方式3 文件内容追加
f = open("C:/Users/xiong/Desktop/word.txt","a",encoding="utf-8")

# 写入
f.write("hello world")
# 刷新
f.flush()
# 关闭 close之前会自动flush刷新
f.close()