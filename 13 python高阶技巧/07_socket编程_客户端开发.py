"""
演示socket客户端开发
"""
import socket
# 创建socket对象
socket_client = socket.socket()
# 连接到服务器
socket_client.connect(("127.0.0.1", 8888))
# 发送消息
while True:
    msg = input("请输入你和服务端回复的信息:")
    if msg == 'exit':
        break
    socket_client.send(msg.encode("utf-8"))
    # 接受返回消息
    recv_data = socket_client.recv(1024)
    print(f"服务端回复的信息是:{recv_data.decode('utf-8')}")

# 关闭链接
socket_client.close()