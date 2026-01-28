

def user_info(name,age,gender):

  print(f"您的名字是{name},年龄是{age},性别是{gender}")

# 位置调用(位置参数)
user_info("熊忠健",26,"男")
# 错误位置调用
user_info(26,"熊忠健","男")

# 关键字参数
user_info(name="熊忠健",age=26,gender="男")

# 关键字支持位置混乱
# 语法:user_info(形参=实参,.....)
user_info(gender="男",name="熊忠健",age=26)

# 混用 如果混用 位置参数必须在关键字参数的左侧
user_info("大中华",age=24,gender="女")

# 回忆
print("你好",end="\t") # 你好是位置参数第一位  end= 是关键字参数

