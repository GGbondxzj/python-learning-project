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

# collect算子，输出RDD为list对象
rdd_list:list = rdd.collect()
print(rdd_list)
print(type(rdd_list))

# reduce算子，按照传入的逻辑进行聚合
num = rdd.reduce(lambda a,b:a+b)
print(num)

# take算子,取出RDD前N个元素，组成list返回
take_list = rdd.take(5)
print(take_list)

# count 统计rdd内有多少条数据，返回值为数字
num_count = rdd.count()
print(num_count)