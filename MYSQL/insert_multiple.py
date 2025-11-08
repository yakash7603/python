import sqlite3

try:
    connection = sqlite3.connect("jyakash_db.db")
    cursor = connection.cursor()
    insert_data_query = """
        INSERT INTO student(name,email,course,cgpa) VALUES (?,?,?,?)
        """
    student_records=[
        ("kiran","kiran@gmail.com","ECE",7.8),
        ("chitra","chitra@gmail.com","AIML",6.9),
        ("prakash","prakash@gmail.com","AIDS",7.2),
        ("kavitha","kavitha@gmail.com","MECH",8.8)
        ]
    cursor.executemany(insert_data_query, student_records)
    connection.commit()
    print("All student records inserted successfully")
except sqlite3.Error as error:
    print(error)
finally:
    cursor.close()
    connection.close()

