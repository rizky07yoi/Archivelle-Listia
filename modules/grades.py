"""Grade recording and average calculation."""
from modules.common import required_input, read_score, print_table, pause


def letter_grade(score):
    """Convert a numeric score into a letter grade."""
    if score >= 85:
        return "A"
    if score >= 75:
        return "B"
    if score >= 65:
        return "C"
    if score >= 50:
        return "D"
    return "E"


def grade_menu(connection):
    while True:
        print("\n--- GRADE MANAGEMENT ---")
        print("1. Record grade\n2. View grades\n3. Student average\n0. Back")
        choice = input("Select: ").strip()
        if choice == "1":
            student_id = required_input("Student ID: ")
            student = connection.execute(
                "SELECT student_id FROM students WHERE student_id=?", (student_id,)
            ).fetchone()
            if not student:
                print("Student ID does not exist. Add the student first.")
            else:
                course = required_input("Course name: ")
                score = read_score("Score (0-100): ")
                connection.execute(
                    "INSERT INTO grades (student_id, course_name, score) VALUES (?, ?, ?)",
                    (student_id, course, score),
                )
                connection.commit()
                print(f"Grade recorded. Letter grade: {letter_grade(score)}")
            pause()
        elif choice == "2":
            rows = connection.execute(
                "SELECT g.grade_id, g.student_id, s.full_name, g.course_name, g.score "
                "FROM grades g JOIN students s ON s.student_id=g.student_id ORDER BY s.full_name"
            ).fetchall()
            print_table(rows, [("ID", "grade_id"), ("Student ID", "student_id"),
                               ("Name", "full_name"), ("Course", "course_name"),
                               ("Score", "score")])
            pause()
        elif choice == "3":
            student_id = required_input("Student ID: ")
            result = connection.execute(
                "SELECT AVG(score) AS average, COUNT(*) AS total FROM grades WHERE student_id=?",
                (student_id,),
            ).fetchone()
            if not result["total"]:
                print("No grades recorded for this student.")
            else:
                average = result["average"]
                print(f"Average score: {average:.2f}")
                print(f"Letter grade: {letter_grade(average)}")
            pause()
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
