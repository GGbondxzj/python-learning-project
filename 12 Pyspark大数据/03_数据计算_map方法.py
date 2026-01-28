"""
演示RDD的map成员方法的使用
"""

from pyspark import SparkContext, SparkConf
import os
import sys
os.environ['PYSPARK_PYTHON'] = sys.executable
os.environ['PYSPARK_DRIVER_PYTHON'] = sys.executable
conf = SparkConf().setMaster("local[*]").setAppName("test_map")
sc = SparkContext(conf=conf)



# 准备一个RDD
rdd = sc.parallelize([1,2,3,4,5,6])

# 链式调用通过map方法将全部数据都乘以10在加5

rdd2 = rdd.map(lambda x: x*10).map(lambda x: x+5)

print(rdd2.collect())



