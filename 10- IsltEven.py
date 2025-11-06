def check_even_odd(number):
    """
    Determines if a number is even or odd
    Returns a message with the result
    """
    if number % 2 == 0:
        return f"{number} is even"
    else:
        return f"{number} is odd"

def main():
    # Get input from user
    try:
        num = int(input("Enter a number: "))
        # Get result from check_even_odd function
        result = check_even_odd(num)
        # Print the result
        print(result)
    except ValueError:
        print("Please enter a valid number")

if __name__ == "__main__":
    main()