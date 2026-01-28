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
数据定义的类 步骤1设计一个类，可以完成数据的封装 
"""
# 构造方法定义成员变量
class Record:
    def __init__(self,place,infined_people):
        self.place = place
        self.infined_people = infined_people

    def __str__(self):
        return f"{self.place},{self.infined_people}"

"""
步骤2 定义一个抽象类用来做顶层设计，确定有哪些功能需要实现
"""
# 定义抽象类父类
class file_read:
    def read_data(self):
        pass

"""
步骤3.读取文件，生成数据对象
"""
class china_file_read(file_read):
    def __init__(self,path):
        self.path = path

    def read_data(self)->Record:
        f = open(self.path,'r',encoding="utf-8")
        record_list:list[Record] = []
        data = json.load(f)
        data = data["areaTree"][0]["children"]
        for item in data:
            place = item["name"]
            infined_people = item["total"]["confirm"]
            if place in ["上海", "北京", "重庆", "天津"]:
                place = place + "市"
            elif place in ["西藏", "内蒙古"]:
                place = place + "自治区"
            elif place in ["新疆"]:
                place = place + "维吾尔自治区"
            elif place in ["广西"]:
                place = place + "壮族自治区"
            elif place in ["宁夏"]:
                place = place + "回族自治区"
            elif place in ["香港", "澳门"]:
                place = place + "特别行政区"
            else:
                place = place + "省"
            record_list.append(Record(place,infined_people))

        return record_list



if __name__ == '__main__':
    china_read = china_file_read("F:/BaiduNetdiskDownload/资料/第1-12章资料/资料/可视化案例数据/地图数据/疫情.txt")
    data = china_read.read_data()
    for item in data:
        print(item)




