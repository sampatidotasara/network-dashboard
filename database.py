import pymysql

connection = pymysql.connect(
    host="localhost",
    user="network_user",
    password="Network@123",
    database="network_dashboard",
    cursorclass=pymysql.cursors.DictCursor
)
