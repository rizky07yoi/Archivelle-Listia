"""Archivelle-Listia - Student Academic Management System."""
from database import initialize_database, get_connection
from modules.students import student_menu
from modules.schedule import schedule_menu
from modules.assignments import assignment_menu
from modules.grades import grade_menu
from modules.attendance import attendance_menu


def show_main_menu():
    print("\n" + "=" * 48)
    print("       Archivelle-Listia - ACADEMIC MANAGEMENT")
    print("=" * 48)
    print("1. Student Management")
    print("2. Schedule Management")
    print("3. Assignment Manager")
    print("4. Grade Management")
    print("5. Attendance System")
    print("0. Exit")
    print("-" * 48)


def main():
    initialize_database()
    with get_connection() as connection:
        actions = {
            "1": student_menu,
            "2": schedule_menu,
            "3": assignment_menu,
            "4": grade_menu,
            "5": attendance_menu,
        }
        while True:
            show_main_menu()
            choice = input("Select menu: ").strip()
            if choice == "0":
                print("Thank you for using Archivelle-Listia.")
                break
            action = actions.get(choice)
            if action:
                action(connection)
            else:
                print("Invalid choice. Please select 0-5.")


if __name__ == "__main__":
    main()
