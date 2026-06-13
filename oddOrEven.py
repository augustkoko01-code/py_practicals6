# Odd or Even Program
# This program allows the user to enter several integers until 0 is entered.
# It separates the numbers into odd and even lists, sorts them,
# and displays the average of all entered numbers.

# Store all numbers entered by the user
numbers = []

# Keep asking for numbers until the user enters 0
while True:
    num = int(input("Please enter a number (0 to end): "))

    # Stop input when 0 is entered
    if num == 0:
        break

    numbers.append(num)

# Lists to store odd and even numbers
odd = []
even = []

# Separate numbers into odd and even lists
for num in numbers:
    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)

# Sort both lists in ascending order
odd.sort()
even.sort()

# Calculate the total of all entered numbers
total = 0
for num in numbers:
    total += num

# Display results if at least one number was entered
if len(numbers) > 0:
    average = total / len(numbers)

    print(f"Odd numbers: {odd}")
    print(f"Even numbers: {even}")
    print(f"Average = {average:.2f}")
else:
    print("No numbers!")