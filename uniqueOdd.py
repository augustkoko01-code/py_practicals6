# Unique and Odd
# This program finds the first 5 unique odd numbers from a list
# and stores them in a new list before displaying the result.

# Given list
numbers = [2, 7, 11, 6, 7, 3, 17, 7, 12, 41, 8, 11, 13, 10, 15]

# Store unique odd numbers found in the list
findings = []

# Check each number in the list
for num in numbers:
    # Check if the number is odd
    if num % 2 != 0:
        # Add the number only if it is not already in the findings list
        if num not in findings:
            findings.append(num)

        # Stop when 5 unique odd numbers have been found
        if len(findings) >= 5:
            break

# Display the result
print(findings)