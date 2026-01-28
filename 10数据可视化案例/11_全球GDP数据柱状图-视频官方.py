from itertools import count

from pyecharts.charts import Bar, Timeline
from pyecharts.globals import ThemeType
from pyecharts.options import LabelOpts, VisualMapOpts, TitleOpts
from pytz import country_names
# 读取数据
f = open("F:/BaiduNetdiskDownload/资料/第1-12章资料/资料/可视化案例数据/动态柱状图数据/1960-2019全球GDP数据.csv",'r',encoding="GB2312")
data_lines = f.readlines()
# 关闭文件
f.close()
# 删除第一行
data_lines.pop(0)

# 将数据转换为字典存储，格式为
# {年份:[[国家,gdp],[国家,gdp].....],年份:[[国家,gdp],[国家,gdp].....],.....}

# 如果将数据进行排序
my_dict = {}
for i in data_lines:
    year = int(i.split(",")[0])

    country = i.split(",")[1]

    gdp = float(i.split(",")[2])
    try:
        my_dict[year].append([country, gdp])
    except KeyError:
        my_dict[year] = []
        my_dict[year].append([country, gdp])



# 排序年份
sorted_list = sorted(my_dict.keys())
# 创建时间线对象
timeline = Timeline({"theme": ThemeType.LIGHT})


for year in sorted_list:
    my_dict[year].sort(key=lambda x: x[1],reverse=True)
    # 取出本年份前8名的国家
    best_data =  my_dict[year][0:8]
    x_data = []
    y_data = []
    for country_gdp in best_data:
        x_data.append(country_gdp[0])
        y_data.append(country_gdp[1]/100000000)

    # 构建柱状图
    bar = Bar()
    x_data.reverse()
    y_data.reverse()
    bar.add_xaxis(x_data)
    bar.add_yaxis("GDP(亿)",y_data,label_opts=LabelOpts(position="right"))
    # 反转x轴和y轴
    bar.reversal_axis()
    bar.set_global_opts(title_opts=TitleOpts(title=f"{year}年全球前8 GDP国家",pos_left="left",pos_top="1%"))
    timeline.add(bar,str(year))


timeline.add_schema(
        play_interval=1000,
        is_timeline_show=True,
        is_auto_play=True,
        is_loop_play=True,
)
timeline.render("全球GDP数据柱状图-官方.html")