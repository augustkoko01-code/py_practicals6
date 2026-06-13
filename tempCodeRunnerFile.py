# Math Times Table
# This program asks the user to enter a number
# and displays the multiplication table for that
# number from 1 to 10.

# Ask the user to enter a number
num = int(input("Please enter a number: "))

# Display the multiplication table from 1 to 10
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")

# Display a message when the program ends
print("The End")