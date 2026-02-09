
name = input("Enter student name: ")
age_input = input("Enter age: ")
marks_input = input("Enter marks (out of 100): ")

age = int(age_input)
marks = float(marks_input)

print(f"Type of name: {type(name)}")
print(f"Type of age: {type(age)}")
print(f"Type of marks: {type(marks)}")

bonus = 0.05 * marks
total_marks = marks + bonus

if total_marks >= 80:
    grade = "A"
elif total_marks >= 70:
    grade = "B"
elif total_marks >= 60:
    grade = "C"
elif total_marks >= 50:
    grade = "D"
else:
    grade = "Fail"


print("\nStudent Information:")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Original Marks: {marks}")
print(f"Bonus (5%): {bonus}")
print(f"Total Marks: {total_marks}")
print(f"Grade: {grade}")