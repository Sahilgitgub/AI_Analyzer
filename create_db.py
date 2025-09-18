import pymysql

connection = pymysql.connect(host='localhost', user='root', password='1Sahilkh@123')
cursor = connection.cursor()
cursor.execute("CREATE DATABASE IF NOT EXISTS cv;")
connection.commit()
cursor.close()
connection.close()
print("Database 'cv' created or already exists.")