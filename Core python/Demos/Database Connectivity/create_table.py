import mysql.connector as conn 

db_conn = conn.connect(
    host = 'localhost',
    user ="root",
    password = 'vision',
    database = 'course'
    )

query = "create table student (id int primary key, name varchar(20), age int)"

db_cursor = db_conn.cursor()

db_cursor.execute(query)

print("Table created successfully...!")

db_cursor.close()

db_conn.close()
