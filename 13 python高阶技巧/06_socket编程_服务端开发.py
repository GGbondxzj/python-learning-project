"""
演示socket服务端开发
"""

import socket

# 创建socket对象
socket_server = socket.socket()

# 绑定ip地址和端口
socket_server.bind(('127.0.0.1', 8888))

# 监听端口
socket_server.listen(1)
# listen方法内接受一个整数传参数，表示接受的链接数量

# 等待客户端链路
# accept方法返回的是二元元祖(链接对象，客户端地址信息）
# 可以通过变量1，遍历2 = socket_server.accept()的形式，直接接受二元元祖内的两个元素
# accept方法是阻塞的方法，等待客户端的链接，如果没有连接，就卡在这一行不向下执行了
conn,address = socket_server.accept()
print(f"接收到了客户端的链接，客户端的信息是:{address}")

while True:
    # 接受客户端信息
    # recv接受的参数是缓冲区大小，一般给1024即可
    # recv方法的返回值是一个字节数组也就是bytes对象，不是字符串，可以通过decode方法通过utf编码，将字节数据转换为字符串
    data = conn.recv(1024).decode("utf-8")
    print(f"客户端发来的消息是:{data}")

    # 发送回复消息
    msg = input("请输入你和客户端回复的信息:")  # encode可以将字符串编码为字节数组对象
    if msg == 'exit':
        break
    conn.send(msg.encode("utf-8"))

# 关闭链接
conn.close()
socket_server.close()