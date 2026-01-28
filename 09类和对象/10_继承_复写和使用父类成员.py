
class Phone:
    IMEI = None    # 序列号
    producer = "ITCAST"  # 厂商
    def call_by_5g(self):
        print("使用5g网络进行通话")

# 定义子类,复写父类成员
class MyPhone(Phone):
    producer = "ITHEIMA"  # 复写父类的成员属性
    def call_by_5g(self):   # 复写父类的成员方法
        print("开启CPU单核模式,确保通话的时候省电")
        print("使用5g网络进行通话")
        # 方式1
        print(f"父类的厂商是:{Phone.producer}")
        Phone.call_by_5g(self)

        # 方式2
        print(f"父类的厂商是:{super().producer}")
        super().call_by_5g()


phone = MyPhone()
phone.call_by_5g()


