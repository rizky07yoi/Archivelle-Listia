"""Class schedule management."""
from modules.common import required_input, print_table, pause

DAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")


def schedule_menu(connection):
    while True:
        print("\n--- SCHEDULE MANAGEMENT ---")
        print("1. Add schedule\n2. View schedules\n3. Delete schedule\n0. Back")
        choice = input("Select: ").strip()
        if choice == "1":
            course = required_input("Course name: ")
            print("Days:", ", ".join(DAYS))
            day_input = required_input("Day: ").title()
            if day_input not in DAYS:
                print("Invalid day.")
            else:
                start = required_input("Start time (HH:MM): ")
                end = required_input("End time (HH:MM): ")
                room = required_input("Room: ")
                try:
                    if len(start) != 5 or len(end) != 5:
                        raise ValueError
                    connection.execute(
                        "INSERT INTO schedules (course_name, day, start_time, end_time, room) VALUES (?, ?, ?, ?, ?)",
                        (course, day_input, start, end, room),
                    )
                    connection.commit()
                    print("Schedule added.")
                except Exception as error:
                    print(f"Could not add schedule: {error}")
            pause()
        elif choice == "2":
            rows = connection.execute(
                "SELECT schedule_id, course_name, day, start_time, end_time, room FROM schedules "
                "ORDER BY CASE day WHEN 'Monday' THEN 1 WHEN 'Tuesday' THEN 2 WHEN 'Wednesday' THEN 3 "
                "WHEN 'Thursday' THEN 4 WHEN 'Friday' THEN 5 WHEN 'Saturday' THEN 6 ELSE 7 END, start_time"
            ).fetchall()
            print_table(rows, [("ID", "schedule_id"), ("Course", "course_name"),
                               ("Day", "day"), ("Start", "start_time"),
                               ("End", "end_time"), ("Room", "room")])
            pause()
        elif choice == "3":
            try:
                schedule_id = int(required_input("Schedule ID to delete: "))
                cursor = connection.execute("DELETE FROM schedules WHERE schedule_id=?", (schedule_id,))
                connection.commit()
                print("Schedule deleted." if cursor.rowcount else "Schedule not found.")
            except ValueError:
                print("ID must be a number.")
            pause()
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
