import pymysql

# 创建数据库
conn = pymysql.connect(host='localhost', user='root', password='123456')
cursor = conn.cursor()
cursor.execute('CREATE DATABASE IF NOT EXISTS zq_platform CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci')
conn.close()
print('数据库 zq_platform 创建成功')