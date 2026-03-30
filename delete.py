import sqlite3
from tabulate import tabulate

conn = sqlite3.connect('database.db')
print("Opened database successfully")

Delete_id = int(input("Enter the ID of the user you want to delete: "))

conn.execute("DELETE FROM Users WHERE ID = ?", (Delete_id,))
conn.commit()  
cursor = conn.execute("SELECT * FROM Users")
rows = cursor.fetchall()
headers = ["ID", "Name", "Age"]

print(tabulate(rows, headers, tablefmt="grid"))
print("Operation done successfully")
conn.close()
