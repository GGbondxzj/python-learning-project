global name


def fun_menu():
    print(f"{10 * "-"}主菜单{10 * "-"}")
    print(f"{name},您好,欢迎来到黑马银行ATM,请选择操作:")
    print("查询余额  [输入1]")
    print("存款     [输入2]")
    print("取款     [输入3]")
    print("退出     [输入4]")
    i = int(input(f"请输入你的选择："))
    return i

# 查询余额函数
def fun_check():
    print(f"{10*"-"}查询余额{10*"-"}")
    print(f"{name},你好,您当前余额剩余{money}元")
    return money
# 存款函数
def fun_save():
    global money
    save_money = None
    print(f"{10 * "-"}存款{10 * "-"}")
    save_money = int(input(f"{name},你好,您当前需要存入多少元:"))
    print(f"{name},您好,您存款{save_money}元成功:")
    money = money + save_money
    fun_check()
# 取款函数
def fun_withdraw():
    global money
    withdraw_money = None
    print(f"{10 * "-"}取款{10 * "-"}")
    withdraw_money = int(input(f"{name},你好,您当前需要取出多少元:"))
    if withdraw_money > money:
        print(f"{name},您好,您取款{withdraw_money}元失败，余额不足:")
        print(f"{name},你好,您当前余额只有{money}元")
    else:
        print(f"{name},您好,您取款{withdraw_money}元成功:")
        money = money - withdraw_money
        fun_check()
print("欢迎来到黑马ATM")
name = input("请输入你的名字:")
money = 5000000
while True:
    input_num = fun_menu()
    if input_num == 1:
        fun_check()
    elif input_num == 2:
        fun_save()
    elif input_num == 3:
        fun_withdraw()
    elif input_num == 4:
        break
