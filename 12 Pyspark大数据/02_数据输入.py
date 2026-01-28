"""
演示通过PySpark代码加载数据，即数据输入
"""
# 导入包
from pyspark import SparkContext,SparkConf

# 构建对象
conf = SparkConf().setMaster("local[*]").setAppName("test_spark")

sc = SparkContext(conf=conf)

# 通过parallelize方法将Python对象加载到Spark内，成为RDD对象
"""rdd1 = sc.parallelize([1,2,3,4,5,6]) #list列表
rdd2 = sc.parallelize((1,2,3,4,5,6)) # tuple元组
rdd3 = sc.parallelize("asdfgh") # str字符串
rdd4 = sc.parallelize({1, 2, 3, 4, 5, 6}) # 集合set
rdd5 = sc.parallelize({"a":1, "b":2, "c":3}) # dict字典

# 如果要查看RDD里面有什么内容，需要用collect()方法
print(rdd1.collect())
print(rdd2.collect())
print(rdd3.collect())
print(rdd4.collect())
print(rdd5.collect())"""

# 通过textFile方法，读取文件数据加载到Spark内，成为RDD对象
with open("D:/bill.txt", "r", encoding="gbk") as f:
    content = f.read()

with open("D:/bill_utf8.txt", "w", encoding="utf-8") as f:
    f.write(content)

rdd = sc.textFile("D:/bill_utf8.txt",use_unicode=True)
print(rdd.collect())
sc.stop()