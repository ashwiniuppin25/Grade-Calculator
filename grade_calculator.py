"""
Student Grade Calculator
-------------------------
Week 2 Project: Making Decisions & Repeating Tasks in Python

This program:
1. Asks for a student's name and marks
2. Validates the marks (must be a number between 0 and 100)
3. Calculates the grade using if-elif-else logic
4. Prints an encouraging message based on the grade

Grading Logic:
    A : 90-100
    B : 80-89
    C : 70-79
    D : 60-69
    F : 0-59
"""


def get_grade(marks):
    """
    Takes marks (0-100) and returns the grade as a string.
    Uses if-elif-else statements to decide the grade.
    """
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    else:
        return "F"


def get_message(grade):
    """
    Takes a grade and returns an encouraging message for the student.
    """
    messages = {
        "A": "Outstanding! You're a star! 🌟",
        "B": "Very Good! Keep it up! 👍",
        "C": "Good job! A little more effort and you'll shine! 💪",
        "D": "You passed! Let's work harder next time. 📚",
        "F": "Don't give up! Every expert was once a beginner. 🌱",
    }
    return messages[grade]


def get_valid_marks():
    """
    Asks the user to enter marks and keeps asking until the input
    is a valid number between 0 and 100.
    Demonstrates: while loop + basic error handling (try/except).
    """
    while True:
        marks_input = input("Enter marks (0-100): ")

        # Basic error handling: make sure the input is actually a number
        try:
            marks = float(marks_input)
        except ValueError:
            print("❌ Invalid input! Please enter a number.\n")
            continue

        # Input validation: marks must be between 0 and 100
        if marks < 0 or marks > 100:
            print("❌ Marks must be between 0 and 100. Try again.\n")
            continue

        return marks


def display_result(name, marks, grade, message):
    """
    Prints the final formatted result for the student.
    """
    print("\n📊 RESULT FOR", name.upper() + ":")
    print(f"Marks: {marks:.0f}/100")
    print(f"Grade: {grade}")
    print(f"Message: {message}")
    print("-" * 40)


def main():
    """
    Main program loop.
    Lets the user check grades for multiple students until they choose to stop.
    """
    print("=" * 40)
    print("   🎓 STUDENT GRADE CALCULATOR 🎓")
    print("=" * 40)

    while True:
        name = input("\nEnter student name: ").strip()
        while name == "":
            print("❌ Name cannot be empty.")
            name = input("Enter student name: ").strip()

        marks = get_valid_marks()
        grade = get_grade(marks)
        message = get_message(grade)

        display_result(name, marks, grade, message)

        again = input("\nCheck another student? (y/n): ").strip().lower()
        if again != "y":
            print("\n👋 Thank you for using the Grade Calculator. Goodbye!")
            break


if __name__ == "__main__":
    main()
