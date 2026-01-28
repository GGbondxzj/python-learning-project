"""
面向对象,数据分析案例，主业务逻辑代码
实现步骤:
1.设计一个类，可以完成数据的封装
2.设计一个抽象类，定义文件读取的相关功能，并使用子类实现具体功能
3.读取文件，生成数据对象
4.进行数据需求的逻辑计算（计算每一天的销售额）
5.通过Pyecharts进行图形绘制
"""
import json

"""
数据定义的类 步骤1
"""

class Record:
    def __init__(self,date,order_id,money,place):
        self.date = date
        self.order_id = order_id
        self.money = money
        self.place = place

    def __str__(self):
        return f"{self.date},{self.order_id},{self.money},{self.place}"

"""
步骤2 定义一个抽象类用来做顶层设计，确定有哪些功能需要实现
"""
class file_read:
    def read_data(self):
        pass


class jan_file_read(file_read):
    def __init__(self,path):
        self.path = path

    def read_data(self)->Record:
        f = open(self.path,'r',encoding='utf-8')
        f = f.readlines()
        record_list:list[Record] = []
        i = 0
        for item in f:
            item = item.strip()
            item = item.split(',')
            date = item[0]
            order_id = item[1]
            money = item[2]
            place = item[3]
            record_list.append(Record(date,order_id,money,place))
        return record_list

class feb_file_read(file_read):
    def __init__(self,path):
        self.path = path
    def read_data(self)->Record:
        record_list: list[Record] = []
        f = open(self.path,'r',encoding='utf-8')
        f = f.readlines()
        for line in f:
            line = line.strip()
            line = json.loads(line)
            date = line['date']
            order_id = line['order_id']
            money = line['money']
            place = line['province']
            record_list.append(Record(date,order_id,money,place))
        return record_list





if __name__ == "__main__":
   feb_read=feb_file_read("F:/BaiduNetdiskDownload/资料/第13章资料/2011年2月销售数据JSON.txt")
   data = feb_read.read_data()
   for i in data:
       print(i)


