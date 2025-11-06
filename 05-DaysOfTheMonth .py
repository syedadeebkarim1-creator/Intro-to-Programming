# Days of the Month program with leap year handling

# Create dictionary mapping month numbers to days
days_in_month = {
    1: 31,  # January
    2: 28,  # February (non-leap year)
    3: 31,  # March
    4: 30,  # April
    5: 31,  # May
    6: 30,  # June
    7: 31,  # July
    8: 31,  # August
    9: 30,  # September
    10: 31, # October
    11: 30, # November
    12: 31  # December
}

# Get month number from user with validation
while True:
    try:
        month = int(input("Enter the month number (1-12): "))
        if 1 <= month <= 12:
            break
        else:
            print("Please enter a number between 1 and 12.")
    except ValueError:
        print("Invalid input. Please enter a number.")

# Special handling for February (month 2)
if month == 2:
    leap_year = input("Is this a leap year? (yes/no): ").lower().strip()
    if leap_year == "yes":
        days = 29
    else:
        days = days_in_month[2]
else:
    days = days_in_month[month]

# Convert month number to name for better output
month_names = {
    1: "January", 2: "February", 3: "March", 4: "April",
    5: "May", 6: "June", 7: "July", 8: "August",
    9: "September", 10: "October", 11: "November", 12: "December"
}

# Print result
print(f"{month_names[month]} has {days} days.")