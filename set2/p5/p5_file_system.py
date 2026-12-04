# Full name: Jubelle Kate Pridas
# Section: IV-BSIT C
# Activity code: P5 - Student Information File System
# Date: December 4, 2026

import csv
from pathlib import Path

DATA_FILE = Path(__file__).with_name("students.txt")


def get_average(text):
    average = float(text)
    if not 0 <= average <= 100:
        raise ValueError("Average must be from 0 to 100.")
    return average


def find_record(records, student_id):
    for record in records:
        if record["id"].casefold() == student_id.casefold():
            return record
    return None


def load_students():
    records = []
    try:
        # CSV format, pero students.txt pa rin ang pangalan ng file.
        with open(DATA_FILE, "r", encoding="utf-8", newline="") as source:
            for row in csv.reader(source, strict=True):
                if not row:
                    continue
                if len(row) != 4 or any(not field.strip() for field in row):
                    raise ValueError("A saved record has missing fields.")
                student_id, name, course, average = [field.strip() for field in row]
                if find_record(records, student_id):
                    raise ValueError("Duplicate student ID in students.txt.")
                records.append({"id": student_id, "name": name,
                                "course": course, "average": get_average(average)})
    except FileNotFoundError:
        return []
    return records


def save_students(records):
    with open(DATA_FILE, "w", encoding="utf-8", newline="") as destination:
        writer = csv.writer(destination)
        for record in records:
            writer.writerow([record["id"], record["name"], record["course"],
                             f"{record['average']:.2f}"])
    print(f"Saved {len(records)} student records.")


def ask_text(prompt, previous=None):
    while True:
        value = input(prompt).strip()
        if not value and previous is not None:
            return previous
        if value:
            return value
        print("This field cannot be empty.")


def ask_average(previous=None):
    while True:
        value = input("General average (0-100): ").strip()
        if not value and previous is not None:
            return previous
        try:
            return get_average(value)
        except ValueError:
            print("Enter a numeric average from 0 to 100.")


def show_record(record):
    print(f"{record['id']} | {record['name']} | "
          f"{record['course']} | {record['average']:.2f}")


def list_students(records):
    print("\nID | Full name | Course/section | General average")
    for record in records:
        show_record(record)
    print(f"Total students: {len(records)}")


def add_student(records):
    student_id = ask_text("Student ID: ")
    if find_record(records, student_id):
        print("Student ID already exists.")
        return
    new_record = {"id": student_id, "name": ask_text("Full name: "),
                  "course": ask_text("Course/section: "), "average": ask_average()}
    # Save muna bago idagdag sa list na ginagamit ng menu.
    save_students(records + [new_record])
    records.append(new_record)
    print("Added student:")
    show_record(new_record)


def search_student(records):
    record = find_record(records, ask_text("Student ID to find: "))
    if record:
        print("Student found:")
        show_record(record)
    else:
        print("Student not found.")


def update_student(records):
    record = find_record(records, ask_text("Student ID to update: "))
    if not record:
        print("Student not found.")
        return
    print("Current record:")
    show_record(record)
    print("Press Enter to keep the current value.")
    replacement = {"id": record["id"],
                   "name": ask_text("Full name: ", record["name"]),
                   "course": ask_text("Course/section: ", record["course"]),
                   "average": ask_average(record["average"])}
    revised = records.copy()
    position = records.index(record)
    revised[position] = replacement
    save_students(revised)
    records[position] = replacement
    print("Updated student:")
    show_record(replacement)


def main():
    print("P5 - Student Information File System")
    print("Jubelle Kate Pridas | IV-BSIT C")
    try:
        records = load_students()
    except (OSError, UnicodeError, ValueError, csv.Error) as error:
        print(f"Cannot load students.txt: {error}")
        return
    print(f"Loaded students: {len(records)}")

    while True:
        print("\n1. Add student | 2. Display all | 3. Search by ID | 4. Update | 5. Exit")
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                add_student(records)
            elif choice == "2":
                list_students(records)
            elif choice == "3":
                search_student(records)
            elif choice == "4":
                update_student(records)
            elif choice == "5":
                print("Program closed. Saved records stay in students.txt.")
                return
            else:
                print("Invalid choice. Choose 1 to 5.")
        except (OSError, UnicodeError, csv.Error) as error:
            print(f"Cannot save changes: {error}")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram stopped. Previously saved records are kept.")

# Sanggunian: Python documentation (csv at file handling).
# Draft at testing assistance: OpenAI ChatGPT; review at i-run bago isumite.
