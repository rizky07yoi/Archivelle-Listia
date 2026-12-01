"""Student attendance recording and summaries."""
from modules.common import required_input, read_date, print_table, pause

STATUSES = ("Present", "Absent", "Excused")


def attendance_menu(connection):
    while True:
        print("\n--- ATTENDANCE SYSTEM ---")
        print("1. Record attendance\n2. View attendance\n3. Student attendance summary\n0. Back")
        choice = input("Select: ").strip()
        if choice == "1":
            student_id = required_input("Student ID: ")
            exists = connection.execute(
                "SELECT 1 FROM students WHERE student_id=?", (student_id,)
            ).fetchone()
            if not exists:
                print("Student ID does not exist. Add the student first.")
            else:
                course = required_input("Course name: ")
                attendance_date = read_date("Date (YYYY-MM-DD): ")
                print("Statuses:", ", ".join(STATUSES))
                status = required_input("Status: ").title()
                if status not in STATUSES:
                    print("Invalid status.")
                else:
                    try:
                        connection.execute(
                            "INSERT INTO attendance (student_id, course_name, attendance_date, status) "
                            "VALUES (?, ?, ?, ?)",
                            (student_id, course, attendance_date, status),
                        )
                        connection.commit()
                        print("Attendance recorded.")
                    except Exception as error:
                        print(f"Could not record attendance: {error}")
            pause()
        elif choice == "2":
            rows = connection.execute(
                "SELECT a.attendance_id, a.student_id, s.full_name, a.course_name, "
                "a.attendance_date, a.status FROM attendance a "
                "JOIN students s ON s.student_id=a.student_id ORDER BY a.attendance_date DESC"
            ).fetchall()
            print_table(rows, [("ID", "attendance_id"), ("Student ID", "student_id"),
                               ("Name", "full_name"), ("Course", "course_name"),
                               ("Date", "attendance_date"), ("Status", "status")])
            pause()
        elif choice == "3":
            student_id = required_input("Student ID: ")
            rows = connection.execute(
                "SELECT status, COUNT(*) AS total FROM attendance WHERE student_id=? GROUP BY status",
                (student_id,),
            ).fetchall()
            if not rows:
                print("No attendance records for this student.")
            else:
                totals = {row["status"]: row["total"] for row in rows}
                for status in STATUSES:
                    print(f"{status}: {totals.get(status, 0)}")
                total = sum(totals.values())
                present = totals.get("Present", 0)
                print(f"Present rate: {(present / total * 100):.1f}%")
            pause()
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
