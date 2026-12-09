# Billy Hufstedler
# CIS261
# VIBE Coding 

import os

DATA_FILE = "student_grades.txt"


def calculate_average(test1: float, test2: float, test3: float) -> float:
    """Calculate the average of three test scores rounded to 2 decimal places."""
    return round((test1 + test2 + test3) / 3, 2)


def calculate_grade(average: float) -> str:
    """Return letter grade based on average score (A: 90-100, B: 80-89, C: 70-79, D: 60-69, F: <60)."""
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


def prompt_float(prompt_text: str) -> float:
    """Prompt the user until a valid floating-point number is entered."""
    while True:
        raw_value = input(prompt_text).strip()
        try:
            return float(raw_value)
        except ValueError:
            print("Invalid input. Please enter a numeric score (for example, 85 or 88.5).")


def add_student(students: list[dict]) -> None:
    """Prompt for student name, ID, and three test scores, then add the record."""
    print("\n=== ADD STUDENT ===")
    while True:
        name = input("Enter student name: ").strip()
        if name:
            break
        print("Student name cannot be empty.")

    while True:
        student_id = input("Enter student ID: ").strip()
        if student_id:
            break
        print("Student ID cannot be empty.")

    test1 = prompt_float("Enter Test 1 score: ")
    test2 = prompt_float("Enter Test 2 score: ")
    test3 = prompt_float("Enter Test 3 score: ")

    average = calculate_average(test1, test2, test3)
    grade = calculate_grade(average)

    record = {
        "name": name,
        "id": student_id,
        "test1": float(test1),
        "test2": float(test2),
        "test3": float(test3),
        "average": average,
        "grade": grade,
    }
    students.append(record)

    print(f"\nAdded student: {name} (ID: {student_id})")
    print(f"Average: {average:.2f} | Grade: {grade}")


def print_student_record(student: dict) -> None:
    """Print detailed information for a single student record."""
    print("\nStudent Record:")
    print(f" Name: {student['name']}")
    print(f" ID: {student['id']}")
    print(f" Test 1: {student['test1']:.2f}")
    print(f" Test 2: {student['test2']:.2f}")
    print(f" Test 3: {student['test3']:.2f}")
    print(f" Average: {student['average']:.2f}")
    print(f" Grade: {student['grade']}")


def view_student_record(students: list[dict]) -> None:
    """View a specific student record by Student ID or Name."""
    print("\n=== VIEW STUDENT RECORD ===")
    if not students:
        print("No student records available.")
        return

    lookup = input("Enter student ID or name: ").strip().lower()
    if not lookup:
        print("Please enter a student ID or name.")
        return

    matches = [
        s for s in students
        if lookup == s["id"].lower() or lookup == s["name"].lower() or lookup in s["name"].lower()
    ]
    if not matches:
        print(f"No student record found matching: {lookup}")
        return

    for student in matches:
        print_student_record(student)


def display_all_students_table(students: list[dict]) -> None:
    """Display all student records in a formatted table."""
    print("\n=== ALL STUDENT RECORDS (TABLE) ===")
    if not students:
        print("No student records available.")
        return

    header = (
        f"{'Name':<22} {'ID':<10} {'Test 1':>8} {'Test 2':>8} "
        f"{'Test 3':>8} {'Average':>9} {'Grade':>7}"
    )
    print(header)
    print("-" * len(header))

    for student in students:
        print(
            f"{student['name']:<22} {student['id']:<10} "
            f"{student['test1']:>8.2f} {student['test2']:>8.2f} "
            f"{student['test3']:>8.2f} {student['average']:>9.2f} "
            f"{student['grade']:>7}"
        )

    print("-" * len(header))
    print(f"Total students: {len(students)}")


def search_student_by_name(students: list[dict]) -> None:
    """Search for students by name using case-insensitive matching."""
    print("\n=== SEARCH STUDENT BY NAME ===")
    if not students:
        print("No student records to search.")
        return

    query = input("Enter student name to search: ").strip().lower()
    if not query:
        print("Please enter a name to search.")
        return

    matches = [s for s in students if query in s["name"].lower()]
    if not matches:
        print(f"No student found with name matching: {query}")
        return

    for student in matches:
        print_student_record(student)


def view_class_statistics(students: list[dict]) -> None:
    """Calculate and display class average, highest average, and lowest average."""
    print("\n=== CLASS STATISTICS ===")
    if not students:
        print("No student records available for statistics.")
        return

    averages = [s["average"] for s in students]
    class_avg = round(sum(averages) / len(averages), 2)

    highest_student = max(students, key=lambda s: s["average"])
    lowest_student = min(students, key=lambda s: s["average"])

    print(f"Class Average: {class_avg:.2f}")
    print(f"Highest Average: {highest_student['average']:.2f} ({highest_student['name']})")
    print(f"Lowest Average: {lowest_student['average']:.2f} ({lowest_student['name']})")


def save_students(students: list[dict], filename: str = DATA_FILE) -> bool:
    """Save student records to filename using pipe-delimited format."""
    print("\nSaving records...")
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for s in students:
                line = (
                    f"{s['name']}|{s['id']}|{s['test1']:.2f}|"
                    f"{s['test2']:.2f}|{s['test3']:.2f}|{s['average']:.2f}|{s['grade']}\n"
                )
                file.write(line)
        print(f"Records saved successfully ({len(students)} record(s) in {filename}).")
        return True
    except (OSError, IOError) as err:
        print(f"Error saving records to '{filename}': {err}")
        return False


def load_students(filename: str = DATA_FILE) -> list[dict]:
    """Load student records from filename if it exists, handling malformed lines."""
    students: list[dict] = []
    if not os.path.exists(filename):
        return students

    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line_num, raw_line in enumerate(file, start=1):
                line = raw_line.strip()
                if not line:
                    continue

                parts = line.split("|")
                if len(parts) != 7:
                    print(f"Warning: Skipping malformed record on line {line_num} in {filename}.")
                    continue

                name, student_id, t1_str, t2_str, t3_str, avg_str, grade = [p.strip() for p in parts]
                try:
                    test1 = float(t1_str)
                    test2 = float(t2_str)
                    test3 = float(t3_str)
                    average = round(float(avg_str), 2)
                except ValueError:
                    print(f"Warning: Skipping invalid numeric data on line {line_num} in {filename}.")
                    continue

                students.append({
                    "name": name,
                    "id": student_id,
                    "test1": test1,
                    "test2": test2,
                    "test3": test3,
                    "average": average,
                    "grade": grade,
                })

        print(f"Loaded {len(students)} student record(s) from {filename}.")
    except (OSError, IOError) as err:
        print(f"Error loading records from '{filename}': {err}")

    return students


def is_exit_choice(raw_choice: str, clean_choice: str) -> bool:
    """Return True if user chose Exit (7) or pressed ESC."""
    return clean_choice == "7" or raw_choice in {"\x1b", "^["} or clean_choice in {"\x1b", "^["}


def main() -> None:
    """Run the main Student Record Management System loop."""
    students = load_students(DATA_FILE)

    while True:
        print("\nStudent Record Management System")
        print("1. Add Student")
        print("2. View Student Record")
        print("3. Display All Students (Table)")
        print("4. Class Statistics")
        print("5. Search Student by Name")
        print("6. Save Records")
        print("7. Exit")

        choice = input("Enter your choice: ")
        clean_choice = choice.strip()

        if is_exit_choice(choice, clean_choice):
            save_students(students, DATA_FILE)
            print("Thank you for using Student Record Management System!")
            break
        elif clean_choice == "1":
            add_student(students)
        elif clean_choice == "2":
            view_student_record(students)
        elif clean_choice == "3":
            display_all_students_table(students)
        elif clean_choice == "4":
            view_class_statistics(students)
        elif clean_choice == "5":
            search_student_by_name(students)
        elif clean_choice == "6":
            save_students(students, DATA_FILE)
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()