import mysql.connector as conn 

db_conn = conn.connect(
    host = 'localhost',
    user ="root",
    password = 'vision',
    database = 'course'
    )

select_query = "select * from student"

db_cursor = db_conn.cursor()

db_cursor.execute(select_query)

result = db_cursor.fetchall()
for row in result:
    print(row)

db_cursor.close()

db_conn.close()

print("Data retrieved successfully...!")

