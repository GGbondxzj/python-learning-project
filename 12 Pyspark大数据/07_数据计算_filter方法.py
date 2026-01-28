# 1.构建执行环境入口对象
from pyspark import SparkConf,SparkContext
import os
import sys
os.environ['PYSPARK_DRIVER_PYTHON'] = sys.executable
os.environ['PYSPARK_PYTHON'] = sys.executable
conf = SparkConf().setAppName("WordCount").setMaster("local[*]")
sc = SparkContext(conf=conf)

# 准备1个RDD
rdd = sc.parallelize([1,2,3,4,5,6,7,8,9])

# 对RDD的数据进行偶数过滤
rdd2 = rdd.filter(lambda x : x %2 ==0)

print(rdd2.collect())