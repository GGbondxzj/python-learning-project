"""
简单闭包
"""
# 可以实现内部函数调用外部的变量
def outer(logo):

    def inner(msg):
        print(f"<{logo}>{msg}<{logo}>")
    return inner

fn1 = outer("黑马程序员")
fn1("大家好呀")
fn1("学Python就来")


# 使用nolocal关键字修改外部函数的值
def outer(num1):

    def inner(num2):
        nonlocal num1
        print(num1)
    return inner

fn = outer(10)
fn(10)
fn(10)

# atm案例
def account_create(init_money=0):
    def atm(num,deposit=True):
        nonlocal init_money
        if deposit:
            init_money = init_money + num
            print(f"存款:+{num},账户余额{init_money}")
        else:
            init_money = init_money - num
            print(f"取款:-{num},账户余额{init_money}")

    return atm

at = account_create()
at(100)
at(50,False)


