# import sqlite3

# conn = sqlite3.connect("student_db.sqlite3")
# cursor = conn.cursor()

# try:
#     cursor.execute("ALTER TABLE students ADD COLUMN user_id INTEGER")
#     print("user_id column added successfully!")
# except sqlite3.OperationalError as e:
#     print("Error:", e)

# conn.commit()
# conn.close()




# import sqlite3

# conn = sqlite3.connect("student_db.sqlite3")
# cursor = conn.cursor()

# # Add teacher_id column (nullable)
# cursor.execute("ALTER TABLE attendance ADD COLUMN teacher_id INTEGER;")

# conn.commit()
# conn.close()
# print("teacher_id column added successfully!")


# import sqlite3

# conn = sqlite3.connect("student_db.sqlite3")
# cursor = conn.cursor()

# # Add teacher_id column (nullable, no UNIQUE constraint)
# cursor.execute("ALTER TABLE marks ADD COLUMN teacher_id INTEGER;")

# conn.commit()
# conn.close()
# print("teacher_id column added successfully to marks!")


# import sqlite3

# conn = sqlite3.connect("student_db.sqlite3")
# cursor = conn.cursor()

# # Add teacher_id column (nullable, no UNIQUE constraint)
# cursor.execute("ALTER TABLE assignments ADD COLUMN teacher_id INTEGER;")

# conn.commit()
# conn.close()
# print("teacher_id column added successfully to attendance!")
import sqlite3

# Connect to your database
conn = sqlite3.connect("student_db.sqlite3")
cursor = conn.cursor()

# Add user_id column (nullable, no UNIQUE constraint)
try:
    cursor.execute("ALTER TABLE teachers ADD COLUMN user_id INTEGER;")
    print("user_id column added successfully to teachers!")
except sqlite3.OperationalError as e:
    print(f"Error: {e}")

conn.commit()
conn.close()
