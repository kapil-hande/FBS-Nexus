import mysql.connector as conn 

db_conn = conn.connect(
    host = 'localhost',
    user ="root",
    password = 'vision',
    )

print(db_conn, "Connection successful")


  