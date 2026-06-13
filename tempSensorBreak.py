# This program checks a list of temperatures and displays a message
# if any temperature is higher than the threshold value.

temperatures = [
    28.5, 29.0, 30.2, 31.1, 32.0, 33.4,
    34.0, 35.1, 35.8, 36.0, 35.5, 34.8,
    33.9, 33.0, 32.5, 31.8, 31.0, 30.4,
    29.9, 29.5, 29.1, 28.8, 28.6, 28.4
]

threshold = 25

# Check each temperature in the list.
# Stop when a temperature higher than the threshold is found.
for temp in temperatures:
    if temp > threshold:
        print("Temperature exceeded threshold")
        break

# Check temperatures using their index positions.
# Stop when a temperature higher than the threshold is found.
for i in range(0, len(temperatures)):
    if temperatures[1] > threshold:
        print("Temperature exceeded threshold")
        break