from file_define import *
from pymysql import Connection

conn = Connection(
    host="192.168.50.150",
    port=3306,
    user="root",
    passwd="EGPmae!@#456"
)

print(conn.get_server_info())

cursor = conn.cursor()

jan_read = jan_file_read("F:/BaiduNetdiskDownload/资料/第13章资料/2011年1月销售数据.txt")
jan_data:list[Record] = jan_read.read_data()

feb_read = feb_file_read("F:/BaiduNetdiskDownload/资料/第13章资料/2011年2月销售数据JSON.txt")
feb_data:list[Record] = feb_read.read_data()
all_data:list[Record] = jan_data + feb_data

conn.select_db("itheima")
cursor.execute("drop table all_sale")
cursor.execute("create table all_sale(date varchar(100),order_id varchar(100),money int,place varchar(100))")
for i in all_data:
    sql = f"insert into all_sale(date,order_id,money,place) values('{i.date}','{i.order_id}','{i.money}','{i.place}')"
    cursor.execute(sql)


conn.commit()
conn.close()

