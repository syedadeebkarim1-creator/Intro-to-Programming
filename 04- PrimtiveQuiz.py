# Simple quiz: capital of France, with an option for a 10-question European capitals quiz.

def check_answer(user, correct):
    return user.strip().lower() == correct.lower()

# Step 1-3: single question for France (case-insensitive)
ans = input("What is the capital of France? ").strip()
if check_answer(ans, "Paris"):
    print("Correct. Paris is the capital of France.")
else:
    print("Wrong. The correct answer is Paris.")

# Advanced: offer a full 10-question quiz
run_full = input("Do you want to take a 10-question European capitals quiz? (y/n): ").strip().lower()
if run_full == "y":
    qa = {
        "France": "Paris",
        "Germany": "Berlin",
        "Italy": "Rome",
        "Spain": "Madrid",
        "United Kingdom": "London",
        "Portugal": "Lisbon",
        "Netherlands": "Amsterdam",
        "Belgium": "Brussels",
        "Switzerland": "Bern",
        "Austria": "Vienna"
    }
    score = 0
    for country, capital in qa.items():
        reply = input(f"What is the capital of {country}? ").strip()
        if check_answer(reply, capital):
            print("Correct.")
            score += 1
        else:
            print(f"Wrong. The correct answer is {capital}.")
    print(f"Quiz complete. You scored {score} out of {len(qa)}.")