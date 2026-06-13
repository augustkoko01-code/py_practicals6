# This program stores student marks, calculates the total marks
# for each student, and displays the results in a table.

# List of student names and their marks
student_marks = [
    ['Omar', 10, 20, 37, 10],
    ['Gabriel', 15, 25, 35, 9],
    ['Suriya', 17, 23, 31, 8],
    ['Kim', 18, 22, 32, 7]
]

# Display the table headings
print(f'{"Name":<10}{"PT":<7}{"CT":<7}{"AS":<7}{"Total":<7}')

# Process each student's record
for student in student_marks:
    total = 0

    # Calculate the total marks by adding all scores
    for score in range(1, len(student)):
        total += student[score]

    # Display the student's name, marks, and total
    print(f"{student[0]:<10}"
          f"{student[1]:<7}"
          f"{student[2]:<7}"
          f"{student[3]:<7}"
          f"{total:<7}")