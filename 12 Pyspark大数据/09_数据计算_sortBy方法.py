# 1.构建执行环境入口对象
from pyspark import SparkConf,SparkContext
import os
import sys
os.environ['PYSPARK_DRIVER_PYTHON'] = sys.executable
os.environ['PYSPARK_PYTHON'] = sys.executable
conf = SparkConf().setAppName("WordCount").setMaster("local[*]")
sc = SparkContext(conf=conf)
# 2.读取文件
rdd = sc.textFile("F:/BaiduNetdiskDownload/资料/第15章资料/资料/hello.txt")
# 3.取出全部单词
rdd2 = rdd.flatMap(lambda x:x.split())

# 4.将所有单词都转换为二元元组，单词为key，value设置1
rdd3 = rdd2.map(lambda x:(x,1))
# 5.分组并求和
rdd3 = rdd3.reduceByKey(lambda x,y:x+y)

# 6.对结果进行排序
rdd4 = rdd3.sortBy(lambda x:x[1],ascending=True,numPartitions=1)

print(rdd4.collect())