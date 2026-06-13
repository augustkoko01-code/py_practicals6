# This program displays a list of days based on the number entered by the user.
# A table heading is printed at the start and again after every 7 days.

days = int(input("Enter number of days: "))

for day in range(1, days + 1):
    # Print the table heading every 7 days.
    if (day - 1) % 7 == 0:
        print(f"{'Day':<4}|{'Task(s)':>8}")

    # Print the day number.
    print(f"{day:<4}|")