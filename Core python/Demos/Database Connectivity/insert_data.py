import mysql.connector as conn 

db_conn = conn.connect(
    host = 'localhost',
    user ="root",
    password = 'vision',
    database = 'course'
    )

insert_query = "insert into student (id, name, age) values (%s, %s, %s)"

data = [
    (1, "Alice", 20),
    (2, "Bob", 22),
    (3, "Charlie", 21)
]

db_cursor = db_conn.cursor()

db_cursor.executemany(insert_query, data)

db_conn.commit()

print(db_cursor.rowcount, "Records inserted successfully...!")

db_cursor.close()
db_conn.close()
