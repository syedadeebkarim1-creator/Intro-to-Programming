# Initialize list of names
names = ["Jake", "Zac", "Ian", "Ron", "Sam", "Dave"]

# Get search term from user
search_term = input("Enter a name to search for: ").strip()

# Perform case-insensitive search
found = False
for name in names:
    if name.lower() == search_term.lower():
        found = True
        break

# Display results
if found:
    print(f"'{search_term}' was found in the list.")
else:
    print(f"'{search_term}' was not found in the list.")

# Optional: Show all available names
print("\nAvailable names:", ", ".join(names))


