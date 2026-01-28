"""
演示Python正则表达式使用元字符进行匹配
"""
import re
s = 'itheima @@##Python123 !!666 $$itcast3'

# 找出全部数字匹配
result = re.findall(r'\d',s) # 字符串前面带上r的标记，表示字符串中转义字符无效，就是普通字符
print(result)

# 找出全部特殊字符匹配
result1 = re.findall(r'\W',s) # 字符串前面带上r的标记，表示字符串中转义字符无效，就是普通字符
print(result1)

# 找出全部大小写英文字母匹配
result2 = re.findall(r'[a-zA-Z]',s) # 字符串前面带上r的标记，表示字符串中转义字符无效，就是普通字符
print(result2)

# 找出全部大写英文字母匹配
result3 = re.findall(r'[A-Z]',s) # 字符串前面带上r的标记，表示字符串中转义字符无效，就是普通字符
print(result3)

# 找出全部小写英文字母匹配
result4 = re.findall(r'[a-z]',s) # 字符串前面带上r的标记，表示字符串中转义字符无效，就是普通字符
print(result4)

# 找到全部0-9数字匹配
result5 = re.findall(r'[0-9]',s) # 字符串前面带上r的标记，表示字符串中转义字符无效，就是普通字符
print(result5)

# 匹配账号，只能由字母和数字组成，长度限制6到10位置
s1 = '12345678 0 @#itheima #Python123 323itcast'
r = '^[0-9a-zA-Z]{6,10}$'
result6 = re.findall(r,s1)
print(result6)

# 匹配qq号，要求数字，长度5-11，第一位不为0
s2 = '12345678 0 @#itheima #Python123 323itcast'
r = '^[1-9][0-9]{4,10}$'
result7 = re.findall(r,s2)
print(result7)

# 匹配邮箱地址，只允许qq，163，gmail这三个邮箱地址
r = '(^[\w-]+(\.[\w-]+)*@(qq|163|gmail)(\.[\w-]+)+$)'
s = 'a.b.c.d.e.f.g@qq.com.a.z.c.d.e'
result8 = re.match(r,s)
print(result8)