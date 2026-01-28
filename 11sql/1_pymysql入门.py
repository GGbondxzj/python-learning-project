"""
演示python-pymysql的基础操作
"""
from pymysql import Connection


# 构建到MYSQL数据库的链接
conn = Connection(
    host="192.168.50.150",
    port=3306,
    user="root",
    passwd="EGPmae!@#456"
)
print(conn.get_server_info())
# 执行非查询性质的sql语句
# 获取游标对象
cursor = conn.cursor()
# 选择数据库
"""try:
    conn.select_db("itheima")
    # 执行sql
    # 创建table python(id int)
    cursor.execute("create table python(id int,name varchar(100))")

    # 插入python table数据
    cursor.execute("insert into python(id,name) values(1,'gg bond')")

    # 删除python table数据
    cursor.execute("delete from python where id=1")

    # 删除python整个table
    cursor.execute("drop table python")

    conn.commit()
    print("success")
except Exception as e:
    print(e)
    conn.rollback()
finally:
    cursor.close()
    conn.close()"""


try:
    conn.select_db("itheima")
    #执行查询sql
    cursor.execute("select * from anli")

    #拿去查询结果
    result = cursor.fetchall()
    print(result)

    print("success")
except Exception as e:
    print(e)

finally:
    cursor.close()
    conn.close()

for i in result:
    print(i)



