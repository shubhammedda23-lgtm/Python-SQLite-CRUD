import sqlite3
conn = sqlite3.connect("database.db")
print("Opened database successfully")

# Create table
conn.execute('''CREATE TABLE Users (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    Name CHAR(15),
    Age INTEGER
);''')
print("Table and fields created successfully")

conn.close()

