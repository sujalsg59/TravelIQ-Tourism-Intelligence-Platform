import mysql.connector
from getpass import getpass

connection = mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password=getpass("Enter MySQL password: "),
    database="tourism_analytics",
    use_pure=True
)

cursor = connection.cursor()

cursor.execute("SELECT DATABASE()")

print("Connected to MySQL successfully")
print("Database:", cursor.fetchone()[0])

cursor.execute("SHOW TABLES")

print("\nAvailable tables:")

for table in cursor.fetchall():
    print(table[0])

cursor.close()
connection.close()