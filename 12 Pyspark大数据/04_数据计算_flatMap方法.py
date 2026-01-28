"""
演示RDD的flatMap成员方法的使用
"""

from pyspark import SparkContext,SparkConf
import os
import sys
os.environ['PYSPARK_PYTHON'] = sys.executable
os.environ['PYSPARK_DRIVER_PYTHON'] = sys.executable

conf = SparkConf().setMaster("local").setAppName("flatMap")
sc = SparkContext(conf=conf)

# 准备一个RDD
rdd = sc.parallelize(["ithema itcast 666","itheima itheima itcast","python ithheima"])
# 使用map方法无法接嵌套只能进行拆分
rdd2 = rdd.map(lambda x: x.split(" "))
print(rdd2.collect())

# 使用flatmap方法可以解除嵌套
rdd3 = rdd.flatMap(lambda x: x.split(" "))
print(rdd3.collect())