# student_result.py

student_name = input("Student Name: ")
marks = int(input("Marks: "))

# Determine Grade
if marks >= 90:
    grade = "A"
elif marks >= 80:
    grade = "B"
elif marks >= 70:
    grade = "C"
else:
    grade = "D"

# Determine Pass/Fail Status
if marks >= 40:
    status = "PASS"
else:
    status = "FAIL"

# Display Result
print("\n--- Student Result ---")
print("Student Name:", student_name)
print("Marks:", marks)
print("Grade:", grade)
print("Status:", status)