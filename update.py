import sqlite3
from tabulate import tabulate

conn = sqlite3.connect('database.db')
print("Opened database successfully")

# Input
user_id = int(input("Enter the ID of the user you want to update: "))
new_name = input("Enter the new name: ")
new_age = int(input("Enter the new age: "))

# Update
conn.execute("UPDATE Users SET Name = ?, Age = ? WHERE ID = ?", (new_name, new_age, user_id))
conn.commit()  

# Fetch and display
cursor = conn.execute("SELECT * FROM Users")
rows = cursor.fetchall()

headers = ["ID", "Name", "Age"]  
print(tabulate(rows, headers, tablefmt="grid"))

print("Operation done successfully")
conn.close()
