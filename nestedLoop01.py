# This program displays students' test scores and calculates
# the average score for each student.

students = [['Aaron', 78, 72, 70],
            ['Bob', 83, 88, 50],
            ['Cat', 65, 90, 56]]

# Display the table heading
print(f"{'Name':<10}{'Test1':<10}{'Test2':<10}{'Test3':<10}{'Average':<10}")

# Process each student's record
for student in students:
    total = 0

    # Add all test scores for the current student
    for i in range(1, len(student)):
        total += student[i]

    # Calculate the average score
    average = total / 3

    # Display the student's name, test scores, and average
    print(f"{student[0]:<10}"
          f"{student[1]:<10}"
          f"{student[2]:<10}"
          f"{student[3]:<10}"
          f"{average:<10.2f}")