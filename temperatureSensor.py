# This program calculates the average temperature from a list of
# hourly temperature readings using three different types of loops.

temperatures = [
    28.5, 29.0, 30.2, 31.1, 32.0, 33.4,
    34.0, 35.1, 35.8, 36.0, 35.5, 34.8,
    33.9, 33.0, 32.5, 31.8, 31.0, 30.4,
    29.9, 29.5, 29.1, 28.8, 28.6, 28.4
]

# Calculate the average temperature using a while loop
total = 0
index = 0

while index < len(temperatures):
    total += temperatures[index]
    index += 1

average = total / len(temperatures)
print(f"Average Temperature1: {average:.2f}")

# Calculate the average temperature using a for loop with range()
total = 0

for index in range(len(temperatures)):
    total += temperatures[index]

average = total / len(temperatures)
print(f"Average Temperature2: {average:.2f}")

# Calculate the average temperature using a for-each loop
total = 0

for temp in temperatures:
    total += temp

average = total / len(temperatures)
print(f"Average Temperature3: {average:.2f}")