# 1.构建执行环境入口对象
from pyspark import SparkConf,SparkContext
import os
import sys
os.environ['PYSPARK_DRIVER_PYTHON'] = sys.executable
os.environ['PYSPARK_PYTHON'] = sys.executable
os.environ['HADOOP_HOME'] = "C:\hadoop-3.0.0"
conf = SparkConf().setAppName("WordCount").setMaster("local[*]")
# 修改rdd分区为1个
# 方式1,sparkconf对象设置属性全局并行度为1:
#conf.set('spark.default.parallelism', '1')
sc = SparkContext(conf=conf)


# 准备1个RDD
# 方式2 创建RDD的时候设置(parallelize方法传入numsclices参数为1)
rdd1 = sc.parallelize([1,1,1,2,2,2,4,5,5,7,8,8],numSlices=1)

# 输出到文件中 文件分散在各个文件中
rdd1.saveAsTextFile("D:/output1")