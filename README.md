# 🎓 Student Grade Calculator

A beginner Python project (Week 2: Decisions & Loops) that takes a student's
marks and returns their grade along with an encouraging message.

Built and run using **Anaconda's Jupyter Notebook**.

## 📌 Project Overview

**Goal:** Practice core Python fundamentals — `if-elif-else` conditions,
comparison operators, loops, functions, and basic error handling — by
building a small, useful, real-world program.

**What it does:**
- Asks for a student's name and marks
- Validates that marks are a number between 0 and 100
- Calculates a grade (A–F) based on the marks
- Displays the result with a motivating message
- Lets you check multiple students in one run

## ⚙️ Setup Instructions (Anaconda + Jupyter Notebook)

1. **Install Anaconda** (if not already installed):
   - Download from [anaconda.com/download](https://www.anaconda.com/download)
   - Follow the installer for your OS (Windows/Mac/Linux)

2. **Open Anaconda Navigator** and launch **Jupyter Notebook**
   (or open a terminal / Anaconda Prompt and run):
   ```bash
   jupyter notebook
   ```

3. In the Jupyter file browser that opens in your web browser, navigate to
   this project folder and click on **`grade_calculator.ipynb`** to open it.

4. Run the notebook cells in order:
   - Click the first cell, then press **Shift + Enter** to run it and move
     to the next cell
   - Keep pressing **Shift + Enter** until all cells have run
   - Alternatively, use the menu: **Cell → Run All**

5. When prompted, type your input (student name, marks, y/n) directly into
   the input box that appears **below the running cell** and press **Enter**.

> 💡 **Note:** `grade_calculator.py` (the plain Python script) is also
> included in this repo and contains the exact same code, in case you or
> your grader wants to run it from a terminal with `python3 grade_calculator.py`
> instead of using the notebook. Both work identically — no external
> libraries are required beyond Python's standard built-ins.

## 🗂️ Code Structure

```
grade_calculator/
├── README.md              # Project documentation (this file)
├── grade_calculator.ipynb # Main program — Jupyter Notebook (run this)
├── grade_calculator.py    # Same program as a plain Python script
├── test_cases.txt         # List of test cases and results
└── screenshots/           # Screenshots of the notebook running
```

## 🧠 Technical Details

### Grading Logic

| Marks Range | Grade | Message |
|-------------|-------|---------|
| 90–100      | A     | Outstanding! You're a star! 🌟 |
| 80–89       | B     | Very Good! Keep it up! 👍 |
| 70–79       | C     | Good job! A little more effort and you'll shine! 💪 |
| 60–69       | D     | You passed! Let's work harder next time. 📚 |
| 0–59        | F     | Don't give up! Every expert was once a beginner. 🌱 |

The grade is decided using an **if-elif-else chain** that checks the marks
from highest to lowest range. As soon as a condition is true, that branch
runs and the rest are skipped.

### Functions Used

| Function | Purpose |
|----------|---------|
| `get_grade(marks)` | Takes marks and returns the grade letter using if-elif-else |
| `get_message(grade)` | Takes a grade and returns the matching encouraging message |
| `get_valid_marks()` | Repeatedly asks for marks using a `while` loop until valid input (0–100, numeric) is given |
| `display_result(name, marks, grade, message)` | Formats and prints the final result |
| `main()` | Runs the overall program flow and lets the user check multiple students |

In the notebook, these functions are defined in one cell, and calling
`main()` at the bottom of that same cell starts the program and shows
input boxes right there in Jupyter's output area.

### Input Validation & Error Handling

- **Non-numeric input** (e.g. typing "abc") is caught using a `try/except`
  block around `float()` conversion, so the program doesn't crash.
- **Out-of-range input** (below 0 or above 100) is rejected with a clear
  error message.
- Both checks happen inside a `while True` loop that only exits once valid
  marks are entered — this is the "repeat until a condition is met" pattern
  from `while` loops.
- Empty student names are also rejected and re-prompted.

### Data Flow / Architecture

```
Start
  │
  ▼
Ask for student name  ──► (empty?) ──► ask again
  │
  ▼
Ask for marks (while loop)
  │
  ├─► not a number? ──► show error ──► ask again
  ├─► outside 0-100? ──► show error ──► ask again
  └─► valid ──► continue
  │
  ▼
get_grade(marks)  → decide grade using if-elif-else
  │
  ▼
get_message(grade) → pick encouraging message
  │
  ▼
display_result(...) → print formatted result
  │
  ▼
Ask "check another student?" → yes → loop back to start
                              → no  → end program
```

## 🧪 Testing Evidence

See [`test_cases.txt`](./test_cases.txt) for the full list of test cases,
including:
- Normal cases for every grade (A, B, C, D, F)
- Boundary values (e.g. exactly 90, exactly 60, exactly 0)
- Invalid inputs (non-numeric, negative, above 100, empty name)
- Multi-student loop behavior

All 13 test cases pass. ✅ The notebook's saved cell output shows a real
run with **Priya → 85 → Grade B**, then **Ashu → 92 → Grade A**, as proof
the program executed correctly inside Jupyter.

## 📸 Visual Documentation

See the [`screenshots/`](./screenshots) folder for screenshots of the
Jupyter Notebook running — showing the input boxes, valid marks, invalid
marks, and the multi-student loop in action.

## 💡 Sample Run (as seen in the notebook output)

```
========================================
   🎓 STUDENT GRADE CALCULATOR 🎓
========================================

Enter student name:  Priya
Enter marks (0-100):  85

📊 RESULT FOR PRIYA:
Marks: 85/100
Grade: B
Message: Very Good! Keep it up! 👍
----------------------------------------

Check another student? (y/n):  n

👋 Thank you for using the Grade Calculator. Goodbye!
```

## 🚀 Possible Future Improvements

- Save results to a CSV file to track multiple students over time
- Add a GUI using `tkinter` or `ipywidgets` (works well inside Jupyter)
- Add support for different grading scales (e.g. percentage-based systems
  used in different countries)
