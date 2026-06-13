# This program reads student marks from a file, ignores invalid records,
# counts the number of valid students, and calculates the average mark.

with open("sample_marks.txt", "r") as file:
    file.readline()  # Skip the header line

    total_marks = 0
    student_count = 0

    # Read and process each line in the file
    for line in file:
        line = line.strip()  # Remove extra spaces and newline characters

        # Stop reading when the END marker is found
        if line == "END":
            break

        # Skip empty lines
        if line == "":
            continue

        data = line.split(",")

        # Skip records with missing marks
        if len(data) < 2 or data[1].strip() == "":
            continue

        # Add valid marks and count the student
        mark = int(data[1])
        total_marks += mark
        student_count += 1

# Display the results
if student_count > 0:
    average = total_marks / student_count
    print(f"Number of students: {student_count}")
    print(f"Average mark: {average:.2f}")
else:
    print("No valid student records found.")