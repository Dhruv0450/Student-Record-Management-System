# Student Record Management System

A menu-driven command-line Python application for managing student records. It supports adding, viewing, searching, updating and deleting students, and generates class statistics such as the average and the top scorer.


---

## Features

- Add a student with name and marks (0-100)
- View all student records in a numbered list
- Search a student by name (case-insensitive)
- Update a student's marks
- Delete a student record
- Class statistics: total students, total marks, average marks, top student and highest marks
- Input validation for empty names, non-numeric marks and out-of-range marks

---

## Concepts Practiced

- Lists to store multiple records
- Tuples for fixed student data, and why tuples are immutable
- Tuple unpacking (`name, marks = student`)
- Functions to organize code into reusable blocks
- CRUD operations (Create, Read, Update, Delete)
- `enumerate()` for indexed loops
- `max()` with a `lambda` key function
- Exception handling (`try` / `except ValueError`)
- String methods: `strip()`, `lower()`
- `while True` menu loop with `break`

---

## Menu Options

| Choice | Action |
|--------|--------|
| 1 | Add Student |
| 2 | View Students |
| 3 | Search Student |
| 4 | Update Student |
| 5 | Delete Student |
| 6 | Class Statistics |
| 7 | Exit |

---

## How to Run

1. Make sure Python 3 is installed:
   ```bash
   python --version
   ```
2. Clone this repository or download the file.
3. Run the program:
   ```bash
   python student_record_system.py
   ```
   *(Replace the filename with whatever you saved the script as.)*

---

## Sample Output

**Adding and viewing students**

```
MAIN MENU
1. Add Student
2. View Students
3. Search Student
4. Update Student
5. Delete Student
6. Class Statistics
7. Exit

Enter your choice: 1
Enter student name: Rahul Sharma
Enter student marks: 85
Student added successfully!

Enter your choice: 2

--------------------------------------------------
              ALL STUDENTS
--------------------------------------------------
1. Name: Rahul Sharma | Marks: 85.0
--------------------------------------------------
```

**Class statistics**

```
==================================================
              CLASS STATISTICS
==================================================
Total Students : 2
Total Marks    : 177.0
Average Marks  : 88.50
Top Student    : Priya Patel
Highest Marks  : 92.0
==================================================
```

**Validation messages**

```
Name cannot be empty!
Marks must be between 0 and 100!
Invalid marks! Enter a number.
Student not found!
```

---

## Known Limitations

- Records are stored in memory only, so all data is lost when the program exits
- Duplicate names are allowed, and search, update and delete act on the first match

---

## Possible Improvements

- Save and load records using a file (CSV or JSON)
- Add a unique roll number for each student
- Add grades and pass/fail status
- Sort students by marks or name
- Use dictionaries or classes instead of tuples
- Build a GUI or web version

---

## Tech

- **Language:** Python 3
- **Type:** Command-line application

---

## Author

**Dhruv Mahajan**
- GitHub: [Dhruv0450](https://github.com/Dhruv0450)
- LinkedIn: [Dhruv Mahajan](https://www.linkedin.com/in/dhruv-mahajan-0a15213a0/)

---

If you found this useful, consider giving the repo a star.
