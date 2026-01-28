from pyecharts.charts import Line
from pyecharts.options import TitleOpts, LegendOpts, TooltipOpts, VisualMapOpts, ToolboxOpts, LabelOpts
from file_define import *

usa_file = usa_file_read("F:/BaiduNetdiskDownload/资料/第1-12章资料/资料/可视化案例数据/折线图数据/美国.txt")
jp_file = jp_file_read("F:/BaiduNetdiskDownload/资料/第1-12章资料/资料/可视化案例数据/折线图数据/日本.txt")
india_file = india_file_read("F:/BaiduNetdiskDownload/资料/第1-12章资料/资料/可视化案例数据/折线图数据/印度.txt")

us_record_list:list[Record] = usa_file.read_data()
jp_record_list:list[Record] = jp_file.read_data()
india_record_list:list[Record] = india_file.read_data()

usa_x_list: list[str]=[]
usa_y_list: list[int]=[]
jp_x_list: list[str]=[]
jp_y_list: list[int]=[]
india_x_list: list[str]=[]
india_y_list: list[int]=[]

for i in us_record_list:
    usa_x_list.append(str(i.date))
    usa_y_list.append(i.infected_people)
print(usa_x_list)
print(usa_y_list)

for i in jp_record_list:
    jp_x_list.append(str(i.date))
    jp_y_list.append(i.infected_people)
print(jp_x_list)
print(jp_y_list)

for i in india_record_list:
    india_x_list.append(str(i.date))
    india_y_list.append(i.infected_people)
print(india_x_list)
print(india_y_list)

line = Line()
line.add_xaxis(usa_x_list)
line.add_yaxis("美国确诊人数",usa_y_list,color="blue",label_opts=LabelOpts(is_show=False))
line.add_yaxis("日本确诊人数",jp_y_list,color="red",label_opts=LabelOpts(is_show=False))
line.add_yaxis("印度确诊人数",india_y_list,color="yellow",label_opts=LabelOpts(is_show=False))
line.set_global_opts(title_opts=TitleOpts(title="2020年美日印三国确诊人数对比折线图",pos_left="center",pos_bottom="1%"),
    # 是否显示图例组件 控制不控制默认都显示
    legend_opts=LegendOpts(is_show=True),
    #  是否显示提示框组件，包括提示框浮层和 axisPointer
    tooltip_opts=TooltipOpts(is_show=True),
    # 视觉映射功能
    visualmap_opts=VisualMapOpts(is_show=True),
    # 工具箱
    toolbox_opts=ToolboxOpts(is_show=True)
    )

line.render("2020年美日印三国确诊人数对比折线图.html")