import json
from pyecharts.charts import Bar
from pyecharts.globals import ThemeType
from pyecharts.options import LabelOpts, VisualMapOpts, TitleOpts
"""
面向对象,数据分析案例，主业务逻辑代码
实现步骤:
1.设计一个类，可以完成数据的封装
2.设计一个抽象类，定义文件读取的相关功能，并使用子类实现具体功能
3.读取文件，生成数据对象
4.进行数据需求的逻辑计算（计算每一天的销售额）
5.通过Pyecharts进行图形绘制
"""

"""
数据定义的类 步骤1
"""
class Record:
    # 构造方法定义成员变量
    def __init__(self,date,order_id,money,province):
        self.date = date         # 订单日期
        self.order_id = order_id # 订单ID
        self.money = money       # 订单方法
        self.province = province # 销售省份
    def __str__(self):
        return f"{self.date},{self.order_id},{self.money},{self.province}"

"""
步骤2 定义一个抽象类用来做顶层设计，确定有哪些功能需要实现
"""
# 父类实现顶层设计
class File_read:
    def read_data(self) -> list[Record]:
        """读取文件的数据,读到的每一条数据都转换为Record对象,将它们都封装到list内返回即可"""
        pass

# 第一个子类实现TXT文件读取
class TextFileReader(File_read):
    def __init__(self,path):   # 定义成员变量记录文件的路径
        self.path = path

    # 复写
    def read_data(self)->list[Record]:
        f = open(self.path,'r',encoding='utf-8')
        record_list = []
        for line in f.readlines():
            line = line.strip('\n')  # 消除读取到的每一行数据中的\n
            data_list = line.split(',')
            record = Record(data_list[0],data_list[1],int(data_list[2]),data_list[3])
            record_list.append(record)

        f.close()
        return record_list

# 第二个子类实现JSON文件读取
class JSONFileReader(File_read):
    def __init__(self,path):   # 定义成员变量记录文件的路径
        self.path = path

    def read_data(self)->list[Record]:
        f = open(self.path,'r',encoding='utf-8')
        record_list:list[Record] = []
        for line in f.readlines():
            data_dict = json.loads(line)
            record = Record(data_dict["date"],data_dict["order_id"],int(data_dict["money"]),data_dict["province"])
            record_list.append(record)
        f.close()
        return record_list


if __name__ == "__main__":
    txt_file_reader = TextFileReader("F:/BaiduNetdiskDownload/资料/第13章资料/2011年1月销售数据.txt")
    list1 = txt_file_reader.read_data()

    json_file_reader = JSONFileReader("F:/BaiduNetdiskDownload/资料/第13章资料/2011年2月销售数据JSON.txt")
    list2 = json_file_reader.read_data()

    for l in list1:
        print(l)



