"""Assignment tracking."""
from modules.common import required_input, read_date, print_table, pause

STATUSES = ("Pending", "In Progress", "Completed")


def assignment_menu(connection):
    while True:
        print("\n--- ASSIGNMENT MANAGER ---")
        print("1. Add assignment\n2. View assignments\n3. Update status\n4. Delete assignment\n0. Back")
        choice = input("Select: ").strip()
        if choice == "1":
            title = required_input("Assignment title: ")
            course = required_input("Course name: ")
            due_date = read_date("Due date (YYYY-MM-DD): ")
            connection.execute(
                "INSERT INTO assignments (title, course_name, due_date) VALUES (?, ?, ?)",
                (title, course, due_date),
            )
            connection.commit()
            print("Assignment added.")
            pause()
        elif choice == "2":
            rows = connection.execute(
                "SELECT assignment_id, title, course_name, due_date, status FROM assignments ORDER BY due_date"
            ).fetchall()
            print_table(rows, [("ID", "assignment_id"), ("Title", "title"),
                               ("Course", "course_name"), ("Due date", "due_date"),
                               ("Status", "status")])
            pause()
        elif choice == "3":
            try:
                assignment_id = int(required_input("Assignment ID: "))
                print("Statuses:", ", ".join(STATUSES))
                status = required_input("New status: ").title()
                if status not in STATUSES:
                    print("Invalid status.")
                else:
                    cursor = connection.execute(
                        "UPDATE assignments SET status=? WHERE assignment_id=?",
                        (status, assignment_id),
                    )
                    connection.commit()
                    print("Status updated." if cursor.rowcount else "Assignment not found.")
            except ValueError:
                print("ID must be a number.")
            pause()
        elif choice == "4":
            try:
                assignment_id = int(required_input("Assignment ID to delete: "))
                cursor = connection.execute("DELETE FROM assignments WHERE assignment_id=?", (assignment_id,))
                connection.commit()
                print("Assignment deleted." if cursor.rowcount else "Assignment not found.")
            except ValueError:
                print("ID must be a number.")
            pause()
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
