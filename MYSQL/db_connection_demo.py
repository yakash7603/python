import sqlite3

try:
    # connect to the database
    connection = sqlite3.connect('JYAKASH_db.db')
    cursor = connection.cursor()
    # select and print data
    cursor.execute("SELECT * FROM student")
    print("students in the database:")
    for row in cursor.fetchall():
        print(row)
except sqlite3.error as e:
   print(f"sqlite error: {e}")
finally:
    if connection:
        connection.close()

