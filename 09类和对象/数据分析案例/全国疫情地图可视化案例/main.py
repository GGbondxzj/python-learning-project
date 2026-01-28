from pyecharts.charts import Map
from pyecharts.options import TitleOpts, VisualMapOpts
from file_define import *

china_file = china_file_read("F:/BaiduNetdiskDownload/资料/第1-12章资料/资料/可视化案例数据/地图数据/疫情.txt")

china_record_list:list[Record]= china_file.read_data()
all_list = []

for item in china_record_list:
    all_list.append((item.place,item.infined_people))
print(all_list)
map = Map()
map.set_global_opts(
    title_opts=TitleOpts(title="全国疫情分布数量图",pos_left="center",pos_bottom="1%"),
visualmap_opts=VisualMapOpts(
        is_show=True,
        is_piecewise=True,
        pieces=[
            {"min":1,"max":99,"label":"1-99人","color":"#0000FF"},
            {"min":100,"max":999,"label":"100-999人","color":"#008000"},
            {"min":1000, "max":4999, "label": "1000-4999人", "color": "#FFFF00"},
            {"min":5000, "max":9999, "label": "5000-9999人", "color": "#FFA500"},
            {"min":10000, "max":99999, "label": "10000-99999人", "color": "#FF0000"},
            {"min":100000, "label": "100000+人", "color": "#000000"},

        ]

        )
)
map.add("各省份确诊人数",all_list,"china")
map.render("中国各省疫情分布图.html")

