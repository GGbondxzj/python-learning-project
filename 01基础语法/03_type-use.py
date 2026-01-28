
# type查看变量类型

'''
age = 26
name = 'xiong'
money = (1,2)
icecream = [1,2]
cola = {1,2}
cookie = {'name':'xiong'}

print(type(age))
print(type(name))
print(type(money))
print(type(icecream))
print(type(cola))
print(type(cookie))
'''
age = 26
name = 'xiong'
money = (1,2)
icecream = [1,2]
cola = {1,2}
cookie = {'name':'xiong'}

# 将类型信息记录到变量中在print输出
int_type = type(26)
string_type = type(name)
tuple_type = type(money)
list_type = type(icecream)
set_type = type(cola)
dict_type = type(cookie)

print(int_type)
print(string_type)
print(tuple_type)
print(list_type)
print(set_type)
print(dict_type)


print(type(True))