"""
演示全国疫情可视化地图开发
"""

import json
from pandas.io.stata import value_label_mismatch_doc

# 读取数据文件
f = open("F:/BaiduNetdiskDownload/资料/第1-12章资料/资料/可视化案例数据/地图数据/疫情.txt",'r',encoding='utf-8')

f_data = f.read() # 全部数据
# 关闭文件
f.close()
f_data = f_data.replace('"lastUpdateTime":"2021-08-18 10:53:30",',"")

# 取到各省数据
# 将字符串json转换为python的字典
data_dict = json.loads(f_data)   # 基础数据字典

# 从字典中取出省份的数据
province_data = data_dict["areaTree"][0]["children"]

chn_list = []

# 组装每个省份和确诊人数为元组，并各个省的数据都封装入列表内
for i in province_data:
    value = i["name"]   # 获取省份名称
    if value in ["上海","北京","重庆","天津"]:
        value = value + "市"
    elif value in ["西藏","内蒙古"]:
        value = value + "自治区"
    elif value in ["新疆"]:
        value = value + "维吾尔自治区"
    elif value in ["广西"]:
        value = value + "壮族自治区"
    elif value in ["宁夏"]:
        value = value + "回族自治区"
    elif  value in ["香港","澳门"]:
        value = value + "特别行政区"
    else:
        value = value+"省"
    value1 = i["total"]["confirm"]  # 获取确诊人数

    chn_list.append((value,value1))

print(chn_list)

from pyecharts.charts import Map
from pyecharts.options import TitleOpts, VisualMapOpts
# 创建地图对象
map = Map()

# 设置全局配置定制分段的视觉映射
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

# 添加数据
map.add("各省份确诊人数",chn_list,"china")
#map.add("各省份确诊人数",chn_list,"china,henan")
# 绘图
map.render("全国疫情地图.html")