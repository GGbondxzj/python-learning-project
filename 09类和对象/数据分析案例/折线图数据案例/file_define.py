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
# 构造方法定义成员变量
class Record:
    def __init__(self,date,infected_people):
        self.date = date
        self.infected_people = infected_people
    def __str__(self):
        return f"{self.date},{self.infected_people}"


"""
步骤2 定义一个抽象类用来做顶层设计，确定有哪些功能需要实现
"""
class file_read:
    def read_data(self)->list[Record]:
        pass


class usa_file_read(file_read):
    def __init__(self, path):  # 定义成员变量记录文件的路径
        self.path = path

    def read_data(self)->list[Record]:
        f = open(self.path,'r',encoding='utf-8')
        f = f.read()
        record_list:list[Record] = []
        f = f.replace("jsonp_1629344292311_69436(","")
        f = f[:-2]
        f = json.loads(f)
        for i in range(269):
            record_date = f["data"][0]["trend"]["updateDate"][i]
            record_infected_people = f["data"][0]["trend"]["list"][0]["data"][i]
            record_list.append(Record(record_date,record_infected_people))
        return record_list

class jp_file_read(file_read):
    def __init__(self, path):
        self.path = path

    def read_data(self)->list[Record]:
        f = open(self.path,'r',encoding='utf-8')
        f = f.read()
        record_list:list[Record] = []
        f = f.replace("jsonp_1629350871167_29498(","")
        f = f[:-2]
        f = json.loads(f)
        for i in range(269):
            record_date = f["data"][0]["trend"]["updateDate"][i]
            record_infected_people = f["data"][0]["trend"]["list"][0]["data"][i]
            record_list.append(Record(record_date,record_infected_people))
        return record_list

class india_file_read(file_read):
    def __init__(self, path):
        self.path = path
    def read_data(self)->list[Record]:
        f = open(self.path,'r',encoding='utf-8')
        f = f.read()
        record_list: list[Record] = []
        f = f.replace("jsonp_1629350745930_63180(", "")
        f = f[:-2]
        f = json.loads(f)
        for i in range(269):
            record_date = f["data"][0]["trend"]["updateDate"][i]
            record_infected_people = f["data"][0]["trend"]["list"][0]["data"][i]
            record_list.append(Record(record_date, record_infected_people))
        return record_list



if __name__ == '__main__':
  usa_file = usa_file_read("F:/BaiduNetdiskDownload/资料/第1-12章资料/资料/可视化案例数据/折线图数据/美国.txt")
  list1 = usa_file.read_data()



