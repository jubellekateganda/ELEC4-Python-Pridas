# ELEC 4 — Python Programming

- **Student:** Jubelle Kate Pridas
- **Section:** IV-BSIT C

## Set 1

| Activity | Description |
| --- | --- |
| [P1 — Student Grade Calculator](set1/p1/) | Enter grades and display the average, highest, lowest, and pass/fail status. |
| [P2 — Custom Module](set1/p2/) | Generate a timestamped grade report using the functions in `student_utils`. |
| [P3 — Student Record Manager](set1/p3/) | Manage student names with case-insensitive duplicate checks and partial search. |
| [P4 — Safe Menu Program](set1/p4/) | Divide numbers and open text files with exception handling. |

### P1 — Run from the repository root

```powershell
python set1/p1/p1_grade_calculator.py
```

![P1 terminal output](set1/p1/screenshots/p1-sample-run.png)

### P2 — Run from the repository root

```powershell
python set1/p2/p2_main.py
```

![P2 terminal output](set1/p2/screenshots/p2-sample-run.png)

### P3 — Run from the repository root

```powershell
python set1/p3/p3_record_manager.py
```

![P3 add, duplicate prevention, and search](set1/p3/screenshots/p3-add-search.png)

![P3 removal and alphabetical display](set1/p3/screenshots/p3-remove-display.png)

### P4 — Run from the repository root

```powershell
python set1/p4/p4_exceptions.py
```

![P4 handled errors in the terminal](set1/p4/screenshots/p4-handled-errors.png)

## Set 2

| Activity | Description |
| --- | --- |
| [P5 — Student Information File System](set2/p5/) | Saves, loads, displays, searches, and updates student records in students.txt. |
| [P6 — Recursion Toolkit](set2/p6/) | Uses recursive functions for factorial, Fibonacci, sum, and list search. |
| [P7 — Student Management System with Classes](set2/p7/) | Connects Student, Course, and Enrollment objects with private-average validation. |
| [P8 — Inheritance and Polymorphism](set2/p8/) | Demonstrates Person, Student, and Teacher with different introductions. |

### P5 — Run from the repository root

```powershell
py set2/p5/p5_file_system.py
```

Choose 1 to add, 2 to display, 3 to search by ID, 4 to update, or 5 to exit. Changes are saved automatically. The text file contains five student records in CSV format.

![P5 saving an average update from 88 to 92](set2/p5/screenshots/P5_UPDATE_SAVED.png)

[Search by ID](set2/p5/screenshots/P5_SEARCH.png) | [Five records after reopening](set2/p5/screenshots/P5_REOPENED.png)

### P6 — Run from the repository root

```powershell
py set2/p6/p6_recursion.py
```

Choose 1 for factorial, 2 for Fibonacci, 3 for sum, 4 for search, or 5 to exit. Fibonacci terms start at F(0). The four recursive functions have no loops; comments identify their base cases and recursive calls.

![P6 sample runs of factorial, Fibonacci, sum, and recursive search](set2/p6/screenshots/P6_ALL_FUNCTIONS.png)

### P7 — Run from the repository root

```powershell
py set2/p7/p7_classes.py
```

No input is needed. The demo displays three students, updates Jubelle's average from 88 to 94, and rejects an invalid average. Enrollment connects a Course object with the Student objects.

![P7 roster before and after an update, with invalid-average validation](set2/p7/screenshots/P7_OUTPUT.png)

### P8 — Run from the repository root

```powershell
py set2/p8/p8_inheritance.py
```

No input is needed. Student and Teacher inherit from Person, call super(), and override introduce(). A single list and loop display the different introductions. The four-sentence comment at the bottom explains inheritance and polymorphism.

![P8 Person, Student, and Teacher introductions](set2/p8/screenshots/P8_OUTPUT.png)
