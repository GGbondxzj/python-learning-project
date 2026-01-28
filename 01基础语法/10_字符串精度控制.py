#m.n精度控制   m：总宽度限制    n： 小数宽度限制
age = 26
height = 175.656

print("年龄%2d岁" % age) # 表示占位数字占用了2个宽度
print("高度%.2f厘米" % height) # 表示m位置不生效，n取后两位数字输出

print("年龄%8d岁" % age) # 表示占位数字占用了2个宽度
print("高度%.2f厘米" % height) # 表示m位置不生效，n取后两位数字输出