"""Student record management."""
from modules.common import required_input, read_int, print_table, pause


def student_menu(connection):
    while True:
        print("\n--- STUDENT MANAGEMENT ---")
        print("1. Add student\n2. View students\n3. Update student\n4. Delete student\n0. Back")
        choice = input("Select: ").strip()
        if choice == "1":
            student_id = required_input("Student ID: ")
            name = required_input("Full name: ")
            department = required_input("Department: ")
            semester = read_int("Semester (1-14): ", 1, 14)
            email = input("Email (optional): ").strip() or None
            try:
                connection.execute(
                    "INSERT INTO students VALUES (?, ?, ?, ?, ?)",
                    (student_id, name, department, semester, email),
                )
                connection.commit()
                print("Student added.")
            except Exception as error:
                print(f"Could not add student: {error}")
            pause()
        elif choice == "2":
            rows = connection.execute(
                "SELECT student_id, full_name, department, semester, email FROM students ORDER BY full_name"
            ).fetchall()
            print_table(rows, [("ID", "student_id"), ("Name", "full_name"),
                               ("Department", "department"), ("Semester", "semester"),
                               ("Email", "email")])
            pause()
        elif choice == "3":
            student_id = required_input("Student ID to update: ")
            existing = connection.execute(
                "SELECT * FROM students WHERE student_id = ?", (student_id,)
            ).fetchone()
            if not existing:
                print("Student not found.")
            else:
                name = input(f"Full name [{existing['full_name']}]: ").strip() or existing["full_name"]
                department = input(f"Department [{existing['department']}]: ").strip() or existing["department"]
                semester_text = input(f"Semester [{existing['semester']}]: ").strip()
                semester = existing["semester"] if not semester_text else int(semester_text)
                email = input(f"Email [{existing['email'] or '-'}]: ").strip()
                email = email or existing["email"]
                if not 1 <= semester <= 14:
                    print("Semester must be between 1 and 14.")
                else:
                    connection.execute(
                        "UPDATE students SET full_name=?, department=?, semester=?, email=? WHERE student_id=?",
                        (name, department, semester, email, student_id),
                    )
                    connection.commit()
                    print("Student updated.")
            pause()
        elif choice == "4":
            student_id = required_input("Student ID to delete: ")
            cursor = connection.execute("DELETE FROM students WHERE student_id=?", (student_id,))
            connection.commit()
            print("Student deleted." if cursor.rowcount else "Student not found.")
            pause()
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
