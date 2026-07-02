import mysql.connector as conn 

db_conn = conn.connect(
    host = 'localhost',
    user ="root",
    password = 'vision',
    )

my_db = "create database course"

db_cursor = db_conn.cursor()

db_cursor.execute(my_db)

print("Database created successfully...!")