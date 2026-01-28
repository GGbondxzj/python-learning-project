from pyecharts.charts import Line
from pyecharts.options import TitleOpts, LegendOpts, TooltipOpts, VisualMapOpts, ToolboxOpts

line = Line()  # 构建折线图对象
# 设置全局配置项set_global_opts来设置
line.set_global_opts(
    # title控制标题名称  pos_left控制标题水平的位置  pos_bottom控制标题垂直位置
    title_opts=TitleOpts(title="温度展示折线图",pos_left="center",pos_bottom="1%"),
    # 是否显示图例组件 控制不控制默认都显示
    legend_opts=LegendOpts(is_show=True),
    #  是否显示提示框组件，包括提示框浮层和 axisPointer
    tooltip_opts=TooltipOpts(is_show=True),
    # 视觉映射功能
    visualmap_opts=VisualMapOpts(is_show=True),
    # 工具箱
    toolbox_opts = ToolboxOpts(is_show=True)
)
line.add_xaxis(["1月19日","1月20日","1月21日"]) # 添加x轴数据
line.add_yaxis("温度",[-21,50,-18])  # 添加Y轴数据

line.render()  # 生成图表