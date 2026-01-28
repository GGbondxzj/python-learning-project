def func(func1):
    result = func1(1,2)
    print(f"结果是:{result}")

# 调用func4次 完成+-*/
# 这些函数仅用一次，不用于重复使用，所以用lambda快速实现
func(lambda x,y:x+y)
func(lambda x,y:x-y)
func(lambda x,y:x*y)
func(lambda x,y:x/y)

# 如果想要重复利用，可以将lambda匿名函数存入变量中使用
# 这个变量就是一个带名字的函数
chengfa = lambda x,y:x*y
print(chengfa(2,3))