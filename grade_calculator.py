# Student Grade Calculator

def calculate_grade(marks):  ## Function to calculate grade based on marks
    if marks >= 90:          # Condition to check if marks are greater than or equal to 90
        print("Grade: A")
        print("Excellent! Keep it up!")
    elif marks >= 80:
        print("Grade: B")
        print("Very Good! Keep going!")
    elif marks >= 70:
        print("Grade: C")
        print("Good Job! You can do better!")
    elif marks >= 60:
        print("Grade: D")
        print("Keep Practicing!")
    elif marks >= 40:
        print("Grade: E")
        print("You Passed! Work harder.")
    else:
        print("Grade: F")
        print("Don't Give Up! Try Again!")

name = input("Enter student name: ")

marks = int(input("Enter marks (0-100): "))

while marks < 0 or marks > 100:
    print("Invalid marks! Please enter marks between 0 and 100.")
    marks = int(input("Enter marks again: "))

print("\n📊 RESULT FOR", name.upper())
print("Student Name:", name)
print("Marks:", marks)

calculate_grade(marks)