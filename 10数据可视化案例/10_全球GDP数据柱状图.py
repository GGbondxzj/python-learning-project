import pandas as  pd
from pyecharts.charts import Bar, Timeline
from pyecharts.globals import ThemeType
from pyecharts.options import LabelOpts, VisualMapOpts, TitleOpts

data = pd.read_csv("F:/BaiduNetdiskDownload/资料/第1-12章资料/资料/可视化案例数据/动态柱状图数据/1960-2019全球GDP数据.csv",encoding="gbk")
my_dict = {}

year = data["year"].to_list()
GDP = data["GDP"].to_list()
rate = data["rate"].to_list()

sorted_year = set(sorted(year))

for x in sorted_year:
    my_list = []
    for i in range(len(year)):
        if year[i] == x:
            value = GDP[i]
            value1 = rate[i]/100000000
            my_list.append([value, value1])
    my_dict[x] = my_list

best_list = []
best_dict = {}

for counter_year in sorted_year:
    best_list = my_dict[counter_year]
    best_list.sort(key=lambda x: x[1],reverse=True)
    best_dict[counter_year] = best_list[:10]


timeline = Timeline({"theme": ThemeType.LIGHT})


for year in sorted_year:
    x_data = []
    y_data = []
    for y in best_dict[year]:
        x_data.append(y[0])
        y_data.append(y[1])

    bar = Bar()
    x_data.reverse()
    y_data.reverse()
    bar.add_xaxis(x_data)
    bar.add_yaxis("GDP(亿)", y_data, label_opts=LabelOpts(position="right"))
    # 反转x轴和y轴
    bar.reversal_axis()
    bar.set_global_opts(title_opts=TitleOpts(title=f"{year}年全球前10 GDP国家", pos_left="left", pos_top="1%"))
    timeline.add(bar, str(year))

timeline.add_schema(
        play_interval=1000,
        is_timeline_show=True,
        is_auto_play=True,
        is_loop_play=True,
)
timeline.render("全球GDP数据柱状图.html")




