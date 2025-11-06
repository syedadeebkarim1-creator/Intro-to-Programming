# Password entry system with attempt limiting

CORRECT_PASSWORD = "12345"
MAX_ATTEMPTS = 5
attempts = 0

print("Password Entry System")
print("--------------------")

while attempts < MAX_ATTEMPTS:
    password = input(f"Enter password (attempts left: {MAX_ATTEMPTS - attempts}): ")
    
    if password == CORRECT_PASSWORD:
        print("Access granted!")
        break
    else:
        attempts += 1
        if attempts < MAX_ATTEMPTS:
            print("Incorrect password. Please try again.")
        else:
            print("Maximum attempts reached! Authorities have been alerted!")