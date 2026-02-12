# Program to find the first non-repeating element in a list of integers
def first_non_repeating(nums):
    """
    Returns the first non-repeating element in the list.
    If no such element exists, returns None.
    """
    if not nums:
        return None  # Empty list case
    # Dictionary to store frequency of each number
    freq = {}
    for num in nums:
        freq[num] = freq.get(num, 0) + 1
    # Find the first element with frequency 1
    for num in nums:
        if freq[num] == 1:
            return num
    return None
if __name__ == "__main__":
    try:
        # Input: space-separated integers
        raw_input = input("Enter integers separated by spaces: ").strip()
        if not raw_input:
            print("List is empty. Please enter some integers.")
        else:
            nums = list(map(int, raw_input.split()))
            result = first_non_repeating(nums)
            if result is not None:
                print(f"The first non-repeating element is: {result}")
            else:
                print("No non-repeating element found.")
    except ValueError:
        print("Invalid input. Please enter integers only.")