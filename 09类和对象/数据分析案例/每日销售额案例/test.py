import json
from idlelib.replace import replace

# 获取美国数据
f = open("F:/BaiduNetdiskDownload/资料/第1-12章资料/资料/可视化案例数据/折线图数据/美国.txt","r",encoding="utf-8")
f = f.read()

data = f.replace("jsonp_1629344292311_69436(","")
data = data[:-2]

data = json.loads(data)

print(data)