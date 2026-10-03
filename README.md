# Student Grades Manager

A small HEMIS-style desktop app for managing student scores, built with **Python** and **PyQt5**.
You can add students' scores by subject, look up a score, and see a student's grades across all subjects.

## Features

- **Add** — enter a student's name, pick a subject and add a score
  - prevents adding the same student + subject twice
  - warns if any field is left empty
- **Points** — look up a student's score for a chosen subject
- **Grades** — show all of a student's subjects with their grade (2–5)
- Multi-window navigation (main menu → Add / Points / Grades → Back)
- Data is stored locally in `data.json`

Subjects: Programming, Mathematics, Religious, Philosophy, History.

## Grading scale

| Score | Grade |
|---|---|
| below 60 | 2 |
| 60 – 74 | 3 |
| 75 – 90 | 4 |
| above 90 | 5 |

## Project structure

| File | Description |
|---|---|
| `main.py` | Main menu window — entry point |
| `add.py` | Add student score window |
| `points.py` | Look up a score by student and subject |
| `grades.py` | Show a student's grades for all subjects |
| `data.json` | Sample data storage |

## Getting started

Requires Python 3.

```bash
git clone https://github.com/abroroff/student-grades-manager.git
cd student-grades-manager
pip install PyQt5
python main.py
```

## Tech stack

Python · PyQt5 · JSON
