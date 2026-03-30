import sqlite3

conn = sqlite3.connect('database.db')
print("Opened database successfully")

while True:
    # Input Name
    Name = input("Enter your name : ")
    if Name.lower() == "exit":
        print("Exiting program.")
        break

    # Input Age
    Age = int(input("Enter your age : "))
    
    # Insert into database
    conn.execute("INSERT INTO Users (Name, Age) VALUES (?, ?)", (Name, Age))
    conn.commit()
    print("Record created successfully\n")

conn.close()

