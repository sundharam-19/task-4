"""
    Finds the minimum element in a rotated sorted list using binary search.
    Handles duplicates and edge cases.
    """
def find_min_in_rotated_sorted(arr):
    if not arr:
        raise ValueError("The list is empty. Cannot find minimum.")
    low, high = 0, len(arr) - 1
    while low < high:
        mid = (low + high) // 2
        # If mid element is greater than the last element,
        # the minimum is in the right half
        if arr[mid] > arr[high]:
            low = mid + 1
        # If mid element is less than the last element,
        # the minimum is in the left half (including mid)
        elif arr[mid] < arr[high]:
            high = mid
        else:
            # When duplicates exist, reduce search space
            high -= 1
    return arr[low]
# Example usage
try:
    nums = [15, 18, 2, 3, 6, 12]  # Rotated sorted list
    print("Minimum element:", find_min_in_rotated_sorted(nums))
    nums2 = [4, 5, 6, 7, 0, 1, 2]
    print("Minimum element:", find_min_in_rotated_sorted(nums2))
    nums3 = [2, 2, 2, 0, 1, 2]  # With duplicates
    print("Minimum element:", find_min_in_rotated_sorted(nums3))
except ValueError as e:
    print("Error:", e)
