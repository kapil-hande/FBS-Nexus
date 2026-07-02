import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="vision",
    database="bankdb"
)

cursor = con.cursor()