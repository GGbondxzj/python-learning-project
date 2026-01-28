"""
演示RDD的reduceByKey成员方法的使用
"""
from pyspark import SparkContext,SparkConf
import os
import sys
os.environ['PYSPARK_DRIVER_PYTHON'] = sys.executable
os.environ['PYSPARK_PYTHON'] = sys.executable

conf = SparkConf().setAppName("flatMap").setMaster("local")
sc = SparkContext(conf=conf)

# 准备一个RDD
rdd = sc.parallelize([('男',17),('男',22),('女',33),('女',37)])
# 求男生和女生两个组的年龄之和
rdd2 = rdd.reduceByKey(lambda x,y:x+y)
print(rdd2.collect())