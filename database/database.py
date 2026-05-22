import mysql.connector

conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="password@123",
    database="student_management"
)

cursor = conn.cursor(buffered=True)

print("database connection executed succesfully")