# Python Basics

A structured collection of Python fundamentals for learning core language concepts, from variables to OOP.

## Contents

| Area | Files | Topics |
|---|---|---|
| Core concepts | `introduction.py`, `assign.py`, `conversions.py`, `loop.py`, `function.py` | Variables, control flow, functions, type casting |
| Data structures | `dict.py`, `set.py`, `tuplex.py`, `nested.py`, `listcomprehension.py` | Lists, dicts, sets, tuples, comprehensions |
| String & methods | `stringmethods.py`, `methods.py` | Built-in string and object methods |
| File I/O | `filehandling.py`, `json_practice.py`, `json_and_csv_read.py`, `csv_write_employees.py` | Reading/writing txt, json, csv files |
| OOP | `oop/` subfolder | Classes, inheritance, polymorphism, abstraction, magic methods |
| Threading | `threading_example.py` | Multithreading basics |
| Exercises | `fizzbuzz.py`, `prime.py`, `hackerrank_exercises.py`, `pattern.py` | Practice problems |

### OOP Subfolder (`oop/`)

`abstract.py` · `classes.py` · `inheritance.py` · `interface.py` · `magic.py` · `polymorphism.py` · `super.py` · `employee_class.py` · `robot_class.py` · `student_grade_class.py` · `method_overriding.py` · `statistics_class.py`

## Data Files (`data/`)

| File | Description |
|---|---|
| `new.txt` | Sample text file used in file-handling exercises |
| `output.txt` | Output written by file I/O scripts |

## Setup

```bash
uv sync
uv run python <script.py>
# For the notebook:
uv run jupyter lab
```

## Requirements

- Python 3.13
- See `pyproject.toml` for full dependency list
