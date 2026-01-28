from pyecharts.charts import Bar, Timeline
from pyecharts.globals import ThemeType
from pyecharts.options import LabelOpts, VisualMapOpts

# 构建柱状图对象
bar1 = Bar()

# 添加x轴数据
bar1.add_xaxis(["中国","美国","英国"])

# 添加Y轴数据
bar1.add_yaxis("GDP",[30,20,10],label_opts=LabelOpts(position="right"))



# 反转x和y轴
bar1.reversal_axis()



# 构建柱状图对象
bar2 = Bar()

# 添加x轴数据
bar2.add_xaxis(["中国","美国","英国"])

# 添加Y轴数据
bar2.add_yaxis("GDP",[40,25,20],label_opts=LabelOpts(position="right"))



# 反转x和y轴
bar2.reversal_axis()

# 构建柱状图对象
bar3 = Bar()

# 添加x轴数据
bar3.add_xaxis(["中国","美国","英国"])

# 添加Y轴数据
bar3.add_yaxis("GDP",[50,45,40],label_opts=LabelOpts(position="right"))



# 反转x和y轴
bar3.reversal_axis()

# 设置时间线主题
timeline = Timeline({"theme":ThemeType.LIGHT})

timeline.add(bar1,"2021年GDP")
timeline.add(bar2,"2022年GDP")
timeline.add(bar3,"2023年GDP")

# 设置自动播放

timeline.add_schema(
    play_interval=1000,
    is_timeline_show=True,
    is_auto_play=True,
    is_loop_play=True,
)
timeline.render("基础柱状图-时间线.html")