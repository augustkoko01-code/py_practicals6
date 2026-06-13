# Test Scores Program
# This program reads student test scores from a file,
# calculates each student's average score, displays the results,
# and finds the student with the highest average score.

with open("scores.txt", "r") as file:
    # Skip the heading line in the file
    file.readline()

    # Store the highest average score and student name
    highest_average = 0
    highest_name = ""

    # Display table heading
    print(f"{'ID':<11}{'Name':<11}{'Test1':<11}{'Test2':<11}{'Average':<11}")

    # Process each student's record
    for line in file:
        # Split the line into individual data items
        data = line.strip().split(',')

        student_id = data[0]
        name = data[1]
        test1 = int(data[2])
        test2 = int(data[3])

        # Calculate the average score
        average = (test1 + test2) / 2

        # Display the student's information
        print(f"{student_id:<11}{name:<11}{test1:<11}{test2:<11}{average:<11.2f}")

        # Check if this is the highest average score so far
        if average > highest_average:
            highest_average = average
            highest_name = name

    # Display the student with the highest average score
    print(f"{highest_name} has the highest average score of {highest_average}")