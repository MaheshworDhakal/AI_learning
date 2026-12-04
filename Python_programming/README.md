# 🐍 Python Programming Notes

A beginner-friendly collection of Python programs and notebooks covering core concepts, from basics to OOP, file handling, and exception handling. Every example is short, commented, and runnable.

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange?logo=jupyter&logoColor=white)
![Level](https://img.shields.io/badge/Level-Beginner-green)

---

## 📚 Topics Covered

| # | Topic | Files |
|---|-------|-------|
| 1 | Basics, Conditions & Branching | `Basic_to_Condition_and_branching.ipynb` |
| 2 | Functions & Recursion | `FunctionandRecursion.ipynb` |
| 3 | List Methods | `ListMethod.py`, `ListMethod2.py` |
| 4 | File Handling | `FileOpen.py`, `WriteFile.py`, `AppendFile.py`, `FileRead.py` |
| 5 | Exception Handling | `ExceptionHandling.py`, `UserdefinedException.py` |
| 6 | Object-Oriented Programming | `OOP_in_python.ipynb` |
| 7 | Polymorphism | `Polymorphism.ipynb` |

---

## 🔍 What's Inside

### Functions & Recursion
- Defining functions, return values, default parameters
- Recursion with a base condition (countdown, factorial)

### List Methods
`append()` · `extend()` · `insert()` · `remove()` · `pop()` · `sort()` · `reverse()` · `index()` · `count()` · `copy()` · `clear()`
Demonstrated with both numbers (`ListMethod.py`) and strings (`ListMethod2.py`).

### File Handling
| Mode | Purpose | Script |
|------|---------|--------|
| `x` | Create a new file (error if it exists) | `FileOpen.py` |
| `w` | Write (overwrites existing content) | `WriteFile.py` |
| `a+` | Append and read back using `seek(0)` | `AppendFile.py` |
| `r` | Read the entire file | `FileRead.py` |

### Exception Handling
- `try` / `except` / `else` / `finally` with `ZeroDivisionError` and `ValueError`
- Custom exception class (`AgeError`) using `raise`

### OOP & Polymorphism
- Classes and objects
- Method overriding (`Animal` → `Dog`, `Cat`)
- Method overloading using `*args`
- Operator overloading using `__add__()`

---

## 📁 Repository Structure

```
├── Basic_to_Condition_and_branching.ipynb
├── FunctionandRecursion.ipynb
├── OOP_in_python.ipynb
├── Polymorphism.ipynb
├── ListMethod.py
├── ListMethod2.py
├── FileOpen.py
├── WriteFile.py
├── AppendFile.py
├── FileRead.py
├── ExceptionHandling.py
├── UserdefinedException.py
├── student.txt
├── myfile.txt
└── README.md
```

---

## 🚀 How to Run

**Python scripts**
```bash
python ListMethod.py
```

**Notebooks**
```bash
pip install notebook
jupyter notebook
```
Or upload the `.ipynb` files to [Google Colab](https://colab.research.google.com/).

> 💡 **File handling order:** run `WriteFile.py` → `AppendFile.py` → `FileRead.py`.
> `FileOpen.py` uses mode `"x"`, so it raises an error if `myfile.txt` already exists. Delete it first to re-run.

---

## 🎯 Learning Outcomes
- Write reusable functions and understand recursion
- Manipulate lists with built-in methods
- Read, write, and append files safely
- Handle errors with built-in and user-defined exceptions
- Apply OOP concepts: overriding, overloading, operator overloading

---

## 👤 Author
**Maheshwor Dhakal**
Computer Engineering Student, Pokhara University

⭐ If you find this repo helpful, consider giving it a star!