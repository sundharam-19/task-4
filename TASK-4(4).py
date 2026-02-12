# Program to find the sum of the first and last digit of an integer

def sum_first_last_digit(num):
    """
    Returns the sum of the first and last digit of the given integer.
    Handles negative numbers by considering their absolute value.
    """
    num = abs(num)  # Ignore sign for digit extraction
    num_str = str(num) #Converts the number to a string to easily access the first and last characters
    # Converts those characters back to integers and sums them
    first_digit = int(num_str[0])
    last_digit = int(num_str[-1])
    return first_digit + last_digit
if __name__ == "__main__":
    try:
        # Take integer input from user
        user_input = int(input("Enter an integer: "))
        result = sum_first_last_digit(user_input)
        print(f"Sum of first and last digit: {result}")
    except ValueError:
        print("Invalid input! Please enter a valid integer.")