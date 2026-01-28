"""
演示多线程编程的使用
"""
import time
import threading

def sing(msg):
    while True:
        print(msg)
        time.sleep(1)

def dance(msg):
    while True:
        print(msg)
        time.sleep(1)

if __name__ == '__main__':
    sing_obj = threading.Thread(target=sing,args=('我在唱歌，啦啦啦.....',))
    dance_obj = threading.Thread(target=dance,kwargs={"msg":'我在跳舞呱呱.....'})
    sing_obj.start()
    dance_obj.start()