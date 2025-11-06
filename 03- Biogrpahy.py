# Exercise 3: Biography - collects name, hometown, and age (with validation)

# Advanced: input() accepts multiple words, so full name (first and second) is handled.
name = input("Enter your full name (first and last): ").strip()
hometown = input("Enter your hometown: ").strip()

# Validate age to ensure an integer is entered
while True:
    age_input = input("Enter your age (numbers only): ").strip()
    try:
        age = int(age_input)
        break
    except ValueError:
        print("Invalid age. Please enter your age using digits (e.g., 25).")

# Store in a dictionary with appropriate data types
bio = {
    "name": name,
    "hometown": hometown,
    "age": age
}

# Print values on separate lines using a single print() statement
print(f"Name: {bio['name']}\nHometown: {bio['hometown']}\nAge: {bio['age']}")