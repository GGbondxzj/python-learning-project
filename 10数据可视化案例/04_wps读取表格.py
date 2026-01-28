import pandas as pd

df = pd.read_excel(r"C:/Users/xiong/Desktop/工作簿1.xlsx")  #

df_time = df["时间"].head(24)
df_tem = df["温度"].head(24)

df_time = df_time.to_list()
print(df_time)
df_tem = df_tem.to_list()
print(df_tem)


from pyecharts.charts import Line
from pyecharts.options import TitleOpts, LegendOpts, TooltipOpts, VisualMapOpts, ToolboxOpts, LabelOpts

line = Line()
line.set_global_opts(
    title_opts=TitleOpts(title="全天温度折线图",pos_left="center",pos_bottom="1%"),
    # 是否显示图例组件 控制不控制默认都显示
    legend_opts=LegendOpts(is_show=True),
    #  是否显示提示框组件，包括提示框浮层和 axisPointer
    tooltip_opts=TooltipOpts(is_show=True),
    # 视觉映射功能
    visualmap_opts=VisualMapOpts(is_show=True),
    # 工具箱
    toolbox_opts=ToolboxOpts(is_show=True)
)

line.add_xaxis(df_time)
line.add_yaxis("温度",df_tem)
line.render("读取wps表格.html")