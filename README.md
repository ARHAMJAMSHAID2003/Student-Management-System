# Student Management System

A Python command-line app for managing one student's course record. View enrolled courses and grades, add or drop a course, and calculate a credit-weighted cumulative GPA (CGPA).

## Getting started

The app uses Python 3.6 or newer and the standard library.

```sh
git clone https://github.com/ARHAMJAMSHAID2003/Student-Management-System.git
cd Student-Management-System
python studentmain.py
```

If your system uses `python3`, run `python3 studentmain.py`. At the login prompts, enter the numeric user ID and password configured in the `Student(...)` call near the top of [studentmain.py](studentmain.py).

## Using the menu

| Option | Action |
| --- | --- |
| 1 | View the letter grade for each enrolled course. |
| 2 | List enrolled courses. |
| 3 | Add a course by entering its name, letter grade, and whole-number credit hours. |
| 4 | Drop a course by entering its name exactly as listed. |
| 5 | Display the CGPA for the current course record. |
| 6 | Log out. |

Enter grades in uppercase. The calculator supports `A`, `A-`, `B+`, `B`, `B-`, `C+`, `C`, `C-`, and `F`. It weights each grade by the course's credit hours. For example, an A (4.0) in a three-credit course and a B (3.0) in a one-credit course give a CGPA of `(4.0 × 3 + 3.0 × 1) / 4 = 3.75`.

## Where records are saved

The app loads `<user_id>_data.json` from the current working directory at startup and saves it after each successful add or drop. Run the app from the repository folder each time to keep using the same record. The repository includes [29235_data.json](29235_data.json) for the configured account.
