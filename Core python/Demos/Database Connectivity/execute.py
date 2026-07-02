import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="vision",
    database="student"
)

cursor = conn.cursor()

cursor.execute(
    "INSERT INTO student VALUES (1, 'Kapil', 21)"
)

conn.commit()
print(cursor.rowcount, "record inserted successfully...!")
cursor.close()
conn.close()

