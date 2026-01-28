# 1.构建执行环境入口对象
import json

from pyspark import SparkConf,SparkContext
import os
import sys
os.environ['PYSPARK_DRIVER_PYTHON'] = sys.executable
os.environ['PYSPARK_PYTHON'] = sys.executable
conf = SparkConf().setAppName("WordCount").setMaster("local[*]")
conf.set('spark.default.parallelism', '1')
sc = SparkContext(conf=conf)

# 读取文件
rdd = sc.textFile("F:/BaiduNetdiskDownload/资料/第15章资料/资料/search_log.txt")
# 过滤文件为rdd2
rdd = rdd.map(lambda x:x.split("\t"))

# 需求1:热门搜索时间段(小时精度)Top3
# 1.1 取消全部的时间转换为小时
rdd2 = rdd.map(lambda x:x[0][:2])
# 1.2 转换为（小时,1)的二元元祖
rdd2 = rdd2.map(lambda x:(x[:2],1))
# 1.3 Key分组聚合Value
rdd2 = rdd2.reduceByKey(lambda x,y:x+y)
# 1.4 排序（降序）
rdd2 = rdd2.sortBy(lambda x:x[1],ascending=False,numPartitions=1)
# 1.5 取前三名
time_list = rdd2.take(3)
# 1.6 打印热门搜索时间段(小时精度)Top3
print(f"热门搜索时间段(小时精度)Top3:{time_list}")


# 需求2: 热门搜索关键词Top3
# 2.1 取出全部的搜索词转换为（词，1）二元元祖
rdd3 = rdd.map(lambda x:(x[2],1))
# 2.2 Key分组聚合Value
rdd3 = rdd3.reduceByKey(lambda x,y:x+y)
# 2.3 排序（降序）
rdd3 = rdd3.sortBy(lambda x:x[1],ascending=False,numPartitions=1)
# 2.4 Top3
keyword_list = rdd3.take(3)
# 2.5 打印热门搜索关键词Top3
print(f"热门搜索关键词Top3:{keyword_list}")

# 需求3：统计黑马程序员关键字在那个时间段被搜索最多
# 3.1 取出全部搜索词为黑马程序员
rdd4 = rdd.filter(lambda x:x[2]=='黑马程序员')
# 3.2 转换为（词，1）二元元祖
rdd4 = rdd4.map(lambda x:(x[0][:2],1))
# 3.3 Key分组聚合Value
rdd4 = rdd4.reduceByKey(lambda x,y:x+y)
# 3.4 排序（降序）
rdd4 = rdd4.sortBy(lambda x:x[1],ascending=False,numPartitions=1)
# 3.5 取第一名
find_list = rdd4.take(1)
print(f"黑马程序员关键字被搜索最多时间段:{find_list}")

# 需求4： 将数据转换为JSON格式，写到文件中
# 4.1 转换为JSON格式的RDD
file_rdd = rdd.map(lambda x:{"time":x[0],"user_id":x[1],"keyword":str(x[2]),"rank1":x[3],"rank2":x[4],"url":x[5]})
# 4.2 写到文件
file_rdd.saveAsTextFile("D:/output_json")
