import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host='localhost',
        user='root',
        password='root123',
        database='MY_LOCAL'
    )

    if connection.is_connected():
        print("✅ Connected to MySQL database")

except Error as e:
    print("❌ Error while connecting to MySQL:", e)