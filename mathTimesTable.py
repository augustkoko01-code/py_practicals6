# Math Times Table
# This program asks the user for a number and displays
# its multiplication table from 1 to 10.

# Ask the user to enter a number
num = int(input("Please enter a number: "))

# Display the multiplication table from 1 to 10
for i in range(1, 11):
    print(f"{num} x {i:<2} = {num * i}")

# Display a message after the table is shown
print("The End")