# 异常的传递性
def func01():
    print("01 start")
    1/0
    print("01 stop")


def func02():
    print("02 start")
    func01()
    print("02 stop")

def main():
    try:
        func02()
    except ZeroDivisionError as e:
        print(e)

main()