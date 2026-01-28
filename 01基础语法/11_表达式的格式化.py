# 表达式：有结果的代码就是表达式
age = 11 * 10 / 2 + 3  #右侧是表达式，给出具体结果赋予age变量

info = "字符串的类型是%s" % type("1a")
print(info)
print("林俊杰的年龄是：%s" % (age/2+10-20))
print(f"林俊杰的年龄是：{age/2+10-20}")

# 小练习 股价小程序
name = "传音"
stock_price = 6.5
stock_code = "003032"
stock_price_daily_growth_factor = 1.2
growth_days = 7

print(f"公司：{name},股票代码：{stock_code},当前股价:{stock_price}")
print("每日增长系数:%.1f,经过%d天的增长后,股价达到了:%.2f"
      %(
          stock_price_daily_growth_factor,
          growth_days,
          stock_price * stock_price_daily_growth_factor ** growth_days )
      )

