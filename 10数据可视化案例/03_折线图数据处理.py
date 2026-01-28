import json
# 获取美国数据
f = open("F:/BaiduNetdiskDownload/资料/第1-12章资料/资料/可视化案例数据/折线图数据/美国.txt","r",encoding="utf-8")

us_data = f.read()
us_data = us_data[26:]
us_data = us_data[:-2]

us_data = json.loads(us_data)

# 获取trend key值

us_trend = us_data["data"][0]["trend"]

# 获取更新日期
us_updateDate = us_trend["updateDate"][0:314]
print(us_updateDate)
# 获取确诊人数
us_ensure = us_trend["list"][0]["data"][0:314]
print(us_ensure)
# 获取治愈人数
us_cure = us_trend["list"][1]["data"][0:314]

# 获取死亡人数
us_dead = us_trend["list"][2]["data"][0:314]


# 获取新增确诊人数
us_addensure = us_trend["list"][3]["data"][0:314]


# 获取日本数据
f = open("F:/BaiduNetdiskDownload/资料/第1-12章资料/资料/可视化案例数据/折线图数据/日本.txt","r",encoding="utf-8")

jp_data = f.read()
jp_data = jp_data[26:]
jp_data = jp_data[:-2]

jp_data = json.loads(jp_data)

# 获取trend key值

jp_trend = jp_data["data"][0]["trend"]

# 获取更新日期
jp_updateDate = jp_trend["updateDate"][1:315]
print(jp_updateDate)
# 获取确诊人数
jp_ensure = jp_trend["list"][0]["data"][1:315]
print(jp_ensure)
# 获取治愈人数
jp_cure = jp_trend["list"][1]["data"][1:315]

# 获取死亡人数
jp_dead = jp_trend["list"][2]["data"][1:315]


# 获取新增确诊人数
jp_addensure = jp_trend["list"][3]["data"][1:315]


# 获取印度数据
f = open("F:/BaiduNetdiskDownload/资料/第1-12章资料/资料/可视化案例数据/折线图数据/印度.txt","r",encoding="utf-8")

india_data = f.read()
india_data = india_data[26:]
india_data = india_data[:-2]

india_data = json.loads(india_data)

# 获取trend key值

india_trend = india_data["data"][0]["trend"]

# 获取更新日期
#india_updateDate = india_trend["updateDate"][321:328]+[" "]+india_trend["updateDate"][328:365]+india_trend["updateDate"][0:269]
india_updateDate = india_trend["updateDate"][0:314]
print(india_updateDate)
# 获取确诊人数
#india_ensure = india_trend["list"][0]["data"][321:328]+[" "]+india_trend["list"][0]["data"][328:365]+india_trend["list"][0]["data"][0:269]
india_ensure = india_trend["list"][0]["data"][0:314]
# 获取治愈人数
india_cure = india_trend["list"][1]["data"][321:328]+[" "]+india_trend["list"][1]["data"][328:365]+india_trend["list"][1]["data"][0:269]

# 获取死亡人数
india_dead = india_trend["list"][2]["data"][321:328]+[" "]+india_trend["list"][2]["data"][328:343]+india_trend["list"][2]["data"][0:269]


# 获取新增确诊人数
india_addensure = india_trend["list"][3]["data"][321:328]+[" "]+india_trend["list"][3]["data"][328:343]+india_trend["list"][3]["data"][0:269]


from pyecharts.charts import Line
from pyecharts.options import TitleOpts, LegendOpts, TooltipOpts, VisualMapOpts, ToolboxOpts, LabelOpts

line = Line()

line.set_global_opts(
    title_opts=TitleOpts(title="2020年美日印三国确诊人数对比折线图",pos_left="center",pos_bottom="1%"),
    # 是否显示图例组件 控制不控制默认都显示
    legend_opts=LegendOpts(is_show=True),
    #  是否显示提示框组件，包括提示框浮层和 axisPointer
    tooltip_opts=TooltipOpts(is_show=True),
    # 视觉映射功能
    visualmap_opts=VisualMapOpts(is_show=True),
    # 工具箱
    toolbox_opts=ToolboxOpts(is_show=True)
)

line.add_xaxis(us_updateDate)
line.add_yaxis("美国确诊人数",us_ensure,color="blue",label_opts=LabelOpts(is_show=False))
line.add_yaxis("日本确诊人数",jp_ensure,color="red",label_opts=LabelOpts(is_show=False))
line.add_yaxis("印度确诊人数",india_ensure,color="green",label_opts=LabelOpts(is_show=False))
#line.add_yaxis("治愈人数",us_cure,color="red")
#line.add_yaxis("死亡人数",us_dead,color="red")
#line.add_yaxis("新增确诊人数",us_addensure,color="red")

line.render()  # 生成图表