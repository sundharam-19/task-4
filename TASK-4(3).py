#Find out the happy numbers
def is_happy_number(n):
    """
    Check if a number is a happy number.
    Returns True if happy, False otherwise.
    """
    seen = set()
    while n != 1 and n not in seen:
        seen.add(n)
        n = sum(int(digit) ** 2 for digit in str(n))
    return n == 1
def count_happy_numbers(num_list):
    """
    Count how many numbers in the list are happy numbers.
    Ignores non-positive integers.
    """
    if not isinstance(num_list, list):
        raise TypeError("Input must be a list of integers.")
    count = 0
    for num in num_list:
        if isinstance(num, int) and num > 0:
            if is_happy_number(num):
                count += 1
    return count
# Example usage
numbers = [10, 501, 22, 37, 100, 999, 87,351]
try:
    result = count_happy_numbers(numbers)
    print(f"Number of happy numbers in the list: {result}")
except Exception as e:
    print(f"Error: {e}")