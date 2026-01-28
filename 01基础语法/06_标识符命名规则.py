# 内容限定
# 限定内容： 中英文、数字和下划线，数字不开头
#1bbb = 10

# 除了下划线特殊符号不允许
#age@ = 10

#age-2 = 10

# 下面是正确示范
age = 10
age1 = 10
age_1 = 10
_age1 = 10
年龄 = 10

# 大小写敏感 不是同一个标识符
age = 20
Age = 10
print(age)
print(Age)

# 标识符命名规则-不可使用关键字
import  keyword
print(keyword.kwlist)

# False = 10
# print(False)

# 变量命名规范-见名知意
# 错误示范
a = "张三"
b = 26

# 正确示范
name = "张三"
age = 26

# 简洁
# 错误示范
one_person_name = "张三"

# 正确示范
name = "张三"

# **变量命名规范-下划线命名法**
# 多个单词组合变量名，要使用下划线做分隔
# 错误示范
firstnumber = 1

# 正确示范
first_number = 1

# **变量命名规范-英文字母全小写**
# 命名变量中的英文字母都小写
# 错误示范
First= 1

# 正确示范
first= 1