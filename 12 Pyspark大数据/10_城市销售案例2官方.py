# 1.构建执行环境入口对象
import json

from pyspark import SparkConf,SparkContext
import os
import sys
os.environ['PYSPARK_DRIVER_PYTHON'] = sys.executable
os.environ['PYSPARK_PYTHON'] = sys.executable
conf = SparkConf().setAppName("WordCount").setMaster("local[*]")
sc = SparkContext(conf=conf)
# 1.1.读取文件
rdd = sc.textFile("F:/BaiduNetdiskDownload/资料/第15章资料/资料/orders.txt")
# 1.2 取出一个JSON字符串
rdd2 = rdd.flatMap(lambda x:x.split("|"))

# 1.3 将一个个JSON字符串转换为字典
dict_rdd = rdd2.map(lambda x: json.loads(x))

# 1.4 取出城市和销售额数据
# (城市,销售额)
rdd3 = dict_rdd.map(lambda x:(x["areaName"],int(x["money"])))

# 1.5 按城市分组按销售额聚合
rdd3 = rdd3.reduceByKey(lambda x,y:x+y)

#1.6 按销售额聚合结果进行排序
rdd3 = rdd3.sortBy(lambda x:x[1],ascending=False,numPartitions=1)
print(f"各个城市销售额排名:{rdd3.collect()}")

# 需求2全部城市都有哪些商品在售卖
# 2.1 取出全部城市的商品类别
rdd4 = dict_rdd.map(lambda x:(x["category"]))
# 2.2 对全部商品类别进行去重
rdd4 = rdd4.distinct()
# 2.3 输出结果
print(f"全部城市售卖商品:{rdd4.collect()}")

# 需求3北京市有哪些商品在售卖
# 3.1 取出所有商品类别和地区
rdd5 = dict_rdd.filter(lambda x:x['areaName']=='北京')
# 3.2 过滤北京市的数据
rdd5 = rdd5.map(lambda x:x['category']).distinct()
# 3.3 输出结果
print(f"北京市售卖商品:{rdd5.collect()}")



