import mysql.connector
database = mysql.connector.connect(
    host= "localhost",
    user = "root",
    passwd = "123456789"
)

conObj = database.cursor()

conObj.execute("CREATE DATABASE vinodrajbhar")

print("All Done")