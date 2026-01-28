import json
from pyecharts.charts import Bar
from pyecharts.globals import ThemeType
from pyecharts.options import LabelOpts, VisualMapOpts, TitleOpts
# 读取并解析数据
with open("F:/BaiduNetdiskDownload/资料/第13章资料/2011年1月销售数据.txt", 'r', encoding='utf-8') as file:
    data_list = []
    for line in file:
        line = line.strip()
        if line:
            data_list.append(line)
with open("F:/BaiduNetdiskDownload/资料/第13章资料/2011年2月销售数据JSON.txt", 'r', encoding='utf-8') as file:
    data_list2 = []
    for line in file:
        line = line.strip()
        if line:
            data_list2.append(json.loads(line))

# 取出1月份日期
date_list = []
for date in data_list:
    date = date.strip().split(',')
    date_list.append(date[0])
date_list = list(set(date_list))
date_list.sort()
print(date_list)
# 取出1月份销售额
money_list = []
for x in date_list:
    money = 0
    for data in data_list:
        data = data.strip().split(',')
        if data[0] == x:
            money += int(data[2])
    money_list.append(int(money))
print(money_list)




# 取出2月份日期
date_list2 = []
for date in data_list2:
    date_list2.append(date['date'])
date_list2 = list(set(date_list2))
date_list2.sort()

print(date_list2)
money_list2 = []
# 取出2月份销售额
for x in date_list2:
    money=0
    for data in data_list2:
        if data['date'] == x:
            money = money + data['money']
    money_list2.append(int(money))

print(money_list2)


bar = Bar()
bar.add_xaxis(date_list)
bar.add_yaxis("销售额",money_list,label_opts=LabelOpts(position="top"))
bar.set_global_opts(
 title_opts=TitleOpts(title="2011年1月全省销售数据柱状图", pos_left="left", pos_top="1%")
)

bar.render("sales_bar_chart1.html")


bar2 = Bar()
bar2.add_xaxis(date_list2)
bar2.add_yaxis("销售额",money_list2,label_opts=LabelOpts(position="top"))
bar2.set_global_opts(
 title_opts=TitleOpts(title="2011年2月全省销售数据柱状图", pos_left="left", pos_top="1%")
)

bar2.render("sales_bar_chart2.html")