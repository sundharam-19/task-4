"""
    Checks if there exists a contiguous sub-list with sum equal to zero.
    Args:
        nums (list): List of integers.
    Returns:
        bool: True if such a sub-list exists, False otherwise.
"""
def has_zero_sum_sublist(nums):
    seen_sums = set()
    current_sum = 0
    for num in nums:
        current_sum += num
        # If current sum is 0, or already seen before, sub-list exists
        if current_sum == 0 or current_sum in seen_sums:
            return True
        seen_sums.add(current_sum)
    return False
if __name__ == "__main__":
    try:
        # Input: space-separated integers
        nums = [4,2,-3,1,6]
        if not nums:
            print("List is empty. Please enter at least one number.")
        else:
            if has_zero_sum_sublist(nums):
                print("Yes, there exists a sub-list with sum equal to zero.")
            else:
                print("No, there is no sub-list with sum equal to zero.")
    except ValueError:
        print("Invalid input. Please enter integers only.")
