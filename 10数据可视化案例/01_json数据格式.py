"""
演示JSON数据和python字典的相互转换
"""

import json
# 准备列表，列表内每一个元素都是字典，将其转换为JSON
data = [{"name":"周杰伦","age":18},{"name":"林军杰","age":22},{"name":"蔡依林","age":25}]

json_str = json.dumps(data,ensure_ascii=False) #转化为json
print(type(json_str))
print(json_str)

# 准备字典，将其转换为JSON
dict_data = {"name":"周杰伦","age":18}

json_str = json.dumps(dict_data,ensure_ascii=False)
print(type(json_str))
print(json_str)

# 将JSON字符串转换为Python数据类型[{k:v,k:v}....]
s = '[{"name": "周杰伦", "age": 18}, {"name": "林军杰", "age": 22}, {"name": "蔡依林", "age": 25}]'
l = json.loads(s)
print(type(l))
print(l)

# 将JSON字符串转换为Python数据类型字典[{k:v,k:v}....]
s1 = '{"name": "周杰伦", "age": 18}'
d = json.loads(s1)
print(type(d))
print(d)