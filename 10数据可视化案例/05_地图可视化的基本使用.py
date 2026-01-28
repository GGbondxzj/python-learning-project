"""
演示地图可视化的基本使用
"""

from pyecharts.charts import Map
from pyecharts.options import TitleOpts, VisualMapOpts

# 准备地图对象
map = Map()

# 设置全局选项
map.set_global_opts(
    title_opts=TitleOpts(title="全国地图",pos_left="center",pos_bottom="1%"),
    visualmap_opts=VisualMapOpts(
        is_show=True,
        is_piecewise=True,
        pieces=[
            {"min":1,"max":9,"label":"1-9人","color":"#CCFFFF"},
            {"min":10,"max":99,"label":"10-99人","color":"#FFFF99"},
            {"min":100, "max":499, "label": "100-499人", "color": "#FF9966"},
            {"min":500, "max":999, "label": "500-999人", "color": "#FF6666"},
        ]

        )
)
# 准备数据
data = [
    ("北京市",99),
    ("上海市",199),
    ("广东省",299),
    ("深圳市",399),
    ("杭州市",499),
]

# 添加数据
map.add("测试地图",data,"china")

# 绘图
map.render()

