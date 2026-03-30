import sqlite3
from tabulate import tabulate

conn = sqlite3.connect('database.db')
print("Opened database successfully\n")

cursor = conn.execute("SELECT ID, Name, Age FROM Users")
rows = cursor.fetchall()
headers = ["ID", "Name", "Age"]

print(tabulate(rows, headers, tablefmt="grid"))
print("\nOperation done successfully")

conn.close()