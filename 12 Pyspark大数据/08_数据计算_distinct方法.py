# 1.构建执行环境入口对象
from pyspark import SparkConf,SparkContext
import os
import sys
os.environ['PYSPARK_DRIVER_PYTHON'] = sys.executable
os.environ['PYSPARK_PYTHON'] = sys.executable
conf = SparkConf().setAppName("WordCount").setMaster("local[*]")
sc = SparkContext(conf=conf)

# 准备1个RDD
rdd = sc.parallelize([1,1,1,2,2,2,4,5,5,7,8,8])

# 对RDD的数据进行去重
rdd2 = rdd.distinct()

print(rdd2.collect())