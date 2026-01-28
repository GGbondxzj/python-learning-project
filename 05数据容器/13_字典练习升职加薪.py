
price_source = {
    "王力宏":{"部门":"科技部","工资":3000,"级别":1},
    "周杰伦":{"部门":"市场部","工资":5000,"级别":2},
    "林俊杰":{"部门":"市场部","工资":7000,"级别":3},
    "张学友":{"部门":"科技部","工资":4000,"级别":1},
    "刘德华":{"部门":"市场部","工资":6000,"级别":2}
}

print(f"全体员工当前信息如下,\n{price_source}")
for key in price_source:
    if price_source[key]["级别"] == 1:
        price_source[key]["工资"] = int(price_source[key]["工资"] + 1000)
        price_source[key]["级别"] = int(price_source[key]["级别"]+1)

print(f"全体员工信息更新后如下,\n{price_source}")