"""
演示河南省疫情可视化地图开发
"""

import json
# 读取数据文件
f = open("F:/BaiduNetdiskDownload/资料/第1-12章资料/资料/可视化案例数据/地图数据/疫情.txt",'r',encoding='utf-8')

f_data = f.read() # 全部数据

# 关闭文件
f.close()

# 取到各省数据
# 将字符串json转换为python的字典
data_dict = json.loads(f_data)   # 基础数据字典

# 从字典中取出省份的数据
henan_data = data_dict["areaTree"][0]["children"][3]["children"]

henan_list = []
for item in henan_data:
    value = item["name"]
    value = value + "市"
    value1 = item["total"]["confirm"]
    henan_list.append((value,value1))

henan_list.append(("济源市",5))
from pyecharts.charts import Map
from pyecharts.options import TitleOpts, VisualMapOpts

map = Map()

map.set_global_opts(
    title_opts=TitleOpts(title="河南省疫情分布图",pos_left="center",pos_bottom="1%"),
    visualmap_opts=VisualMapOpts(is_show=True,is_piecewise=True,
    pieces=[
             {"min":1,"max":9,"label":"1-9人","color":"#0000FF"},
             {"min":10,"max":49,"label":"10-49人","color":"#008000"},
             {"min":50, "max":99, "label": "50-99人", "color": "#FFFF00"},
             {"min":100, "max":199, "label": "100-199人", "color": "#FFA500"},
             {"min":200, "max":499, "label": "200-499人", "color": "#FF0000"},
             {"min":500, "label": "500+人", "color": "#000000"},
    ]
    ),
)

map.add("各城市确诊人数",henan_list,"河南")

map.render("河南省疫情地图.html")