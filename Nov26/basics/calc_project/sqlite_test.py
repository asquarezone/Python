# import sqlite3
# import pathlib
# from contextlib import closing

# db_file = "history.db"


# def db_exists() -> bool:
#     db_path = pathlib.Path(db_file)
#     return db_path.exists()


# def create_db():

#     # Use ':memory:' instead of 'app.db' for a temporary RAM-only database
#     with closing(sqlite3.connect(db_file)) as conn:
#         # 'with conn:' automatically commits changes or rolls back on error
#         with conn:
#             cursor = conn.cursor()

#             # 2. Create a table
#             cursor.execute("""
#                 CREATE TABLE student (
#                     id INTEGER PRIMARY KEY AUTOINCREMENT,
#                     name TEXT NOT NULL,
#                     phone_number TEXT
#                 );
#             """)


# def insert_records():
#     with closing(sqlite3.connect(db_file)) as conn:
#             # 'with conn:' automatically commits changes or rolls back on error
#         with conn:
#             cursor = conn.cursor()

#             # 2. insert
#             cursor.execute("""
#                 INSERT INTO student (name, phone_number)
#                 VALUES
#                     ('Rahul', '9876543210')
                
#             """)

# def delete_records():
#     with closing(sqlite3.connect(db_file)) as conn:
#                 # 'with conn:' automatically commits changes or rolls back on error
#         with conn:
#             cursor = conn.cursor()

#             # 2. insert
#             cursor.execute("""
#                 DELETE FROM student;
                
#             """)

# def get_records():
#     with closing(sqlite3.connect(db_file)) as conn:
#                 # 'with conn:' automatically commits changes or rolls back on error
#         with conn:
#             cursor = conn.cursor()
#             cursor.execute("Select * FROM student")
#             rows = cursor.fetchall()
#             for row in rows:
#                 print(row)

# if __name__ == "__main__":
#     # if db doesnot exist create it
#     if not db_exists():
#         # create db with tables
#         create_db()
#     #insert_records()
#     #delete_records()
#     get_records()


import sqlite3
import pathlib
from contextlib import closing

db_file = "history.db"


def db_exists() -> bool:
    return pathlib.Path(db_file).exists()


def create_db():
    with closing(sqlite3.connect(db_file)) as conn:
        with conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS student (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    phone_number TEXT
                )
            """)


def insert_record():
    name = input("Enter student name: ").strip()
    phone = input("Enter phone number: ").strip()

    if not name:
        print("Name cannot be empty.")
        return

    with closing(sqlite3.connect(db_file)) as conn:
        with conn:
            conn.execute(
                """
                INSERT INTO student (name, phone_number)
                VALUES (?, ?)
                """,
                (name, phone)
            )

    print("Student inserted successfully!")


def get_records():
    with closing(sqlite3.connect(db_file)) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM student")
        rows = cursor.fetchall()

    if not rows:
        print("No student records found.")
        return

    print("\nID\tName\t\tPhone")
    print("-" * 40)

    for row in rows:
        print(f"{row[0]}\t{row[1]:<15}\t{row[2]}")


def get_record():
    student_id = input("Enter student ID: ").strip()

    with closing(sqlite3.connect(db_file)) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM student WHERE id = ?",
            (student_id,)
        )
        row = cursor.fetchone()

    if row:
        print(f"\nID: {row[0]}")
        print(f"Name: {row[1]}")
        print(f"Phone: {row[2]}")
    else:
        print("Student not found.")


def update_record():
    student_id = input("Enter student ID to update: ").strip()

    with closing(sqlite3.connect(db_file)) as conn:
        with conn:
            cursor = conn.cursor()

            cursor.execute(
                "SELECT * FROM student WHERE id = ?",
                (student_id,)
            )
            row = cursor.fetchone()

            if not row:
                print("Student not found.")
                return

            print(f"Current name: {row[1]}")
            print(f"Current phone: {row[2]}")

            name = input("Enter new name (press Enter to keep current): ").strip()
            phone = input("Enter new phone (press Enter to keep current): ").strip()

            name = name if name else row[1]
            phone = phone if phone else row[2]

            cursor.execute(
                """
                UPDATE student
                SET name = ?, phone_number = ?
                WHERE id = ?
                """,
                (name, phone, student_id)
            )

    print("Student updated successfully!")


def delete_record():
    student_id = input("Enter student ID to delete: ").strip()

    with closing(sqlite3.connect(db_file)) as conn:
        with conn:
            cursor = conn.cursor()
            cursor.execute(
                "DELETE FROM student WHERE id = ?",
                (student_id,)
            )

            if cursor.rowcount > 0:
                print("Student deleted successfully!")
            else:
                print("Student not found.")


def delete_all_records():
    confirmation = input(
        "Are you sure you want to delete ALL students? (yes/no): "
    ).strip().lower()

    if confirmation != "yes":
        print("Delete operation cancelled.")
        return

    with closing(sqlite3.connect(db_file)) as conn:
        with conn:
            conn.execute("DELETE FROM student")

    print("All student records deleted!")


def display_menu():
    print("\n========== STUDENT MANAGEMENT ==========")
    print("1. Insert student")
    print("2. Get all students")
    print("3. Get individual student")
    print("4. Update student")
    print("5. Delete individual student")
    print("6. Delete all students")
    print("0. Exit")
    print("========================================")


def main():
    create_db()

    while True:
        display_menu()

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            insert_record()

        elif choice == "2":
            get_records()

        elif choice == "3":
            get_record()

        elif choice == "4":
            update_record()

        elif choice == "5":
            delete_record()

        elif choice == "6":
            delete_all_records()

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
