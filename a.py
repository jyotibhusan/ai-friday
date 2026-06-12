# Sample Python Program
# Calculate average marks of students

students = {
    "Alice": 85,
    "Bob": 92,
    "Charlie": 78,
    "David": 88
}

# Display student marks
print("Student Marks:")
for name, marks in students.items():
    print(f"{name}: {marks}")

# Calculate average
average_marks = sum(students.values()) / len(students)

print("\nAverage Marks:", round(average_marks, 2))

# Find topper
topper = max(students, key=students.get)

print(f"Topper: {topper} ({students[topper]} marks)")