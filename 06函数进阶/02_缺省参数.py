# 缺省参数
"""
name = "熊中间" -->我们传递的
age = 21 -->我们传递的
gender = "男" -->函数自带的

函数的形式参数可以有默认值：
- 当调用函数不传递这个形式参数，则使用默认值
- 如果传递，则以传递的值为主
"""
def user_info(name, age, gender="男"):
    print(f"您的名字是{name},年龄是{age},性别是{gender}")


user_info(name="熊忠健", age=26)
user_info("rose", 26, "女")

# 回忆 end是有默认值的，默认值是end = "\n"
print("你好")
print("哈哈")

# 默认值参数必须在无默认值参数的右侧
# 无默认值参数必须在默认值参数的左侧
def user_info1(name, age=11, gender):
    print(f"您的名字是{name},年龄是{age},性别是{gender}")

user_info1("rose", 11,"女")