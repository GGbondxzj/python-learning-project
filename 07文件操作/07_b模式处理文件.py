# 只有文本文件 -r -w -a模式才能处理，如果是视频等其他类型文件
# 将D盘的 测试.mkv复制到e盘
import fileinput

# 打开
fr = open("D:/word.mkv","rb")
fw = open("E:/word.mkv","wb")

# 关闭
fr.close()
fw.close()