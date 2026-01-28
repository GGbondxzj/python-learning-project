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

# 1.3 各个城市销售额排名
area_sale_list = []

for line in rdd2.collect():
    line = line.strip()
    data = json.loads(line)
    area = (data["areaName"])
    sale = int(data["money"])
    area_sale_list.append((area,sale))
rdd3 = sc.parallelize(area_sale_list)
rdd3 = rdd3.reduceByKey(lambda x,y:x+y)
rdd3 = rdd3.sortBy(lambda x:x[1],ascending=False,numPartitions=1)
print(f"各个城市销售额排名:{rdd3.collect()}")

good_list = []
# 4.全部城市都有哪些商品在售卖
for line in rdd2.collect():
    line = line.strip()
    data = json.loads(line)
    good_list.append(data['category'])

rdd4 = sc.parallelize(good_list)

rdd4 = rdd4.distinct()
print(f"全部城市售卖商品:{rdd4.collect()}")

# 5.北京市有哪些商品在售卖
bj_list = []
for line in rdd2.collect():
    line = line.strip()
    data = json.loads(line)
    area = (data["areaName"])
    if area in '北京':
      bj_list.append(data['category'])

rdd5 = sc.parallelize(bj_list)
rdd5 = rdd5.distinct()
print(f"北京市售卖商品:{rdd5.collect()}")

