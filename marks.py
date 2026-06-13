# This program reads student marks from a file, calculates the
# total number of students, and finds the average score.

with open('marks.txt', 'r') as f:
    lines = f.readlines()

    total = 0
    count = 0

    # Skip the header row and process each student's record
    for i in range(1, len(lines)):
        data = lines[i].strip().split(',')
        total += int(data[2])  # Add the student's score to the total
        count += 1             # Count the number of students

average = total / count

print('Total number of students:', count)
print('Average score: {:.2f}'.format(average))