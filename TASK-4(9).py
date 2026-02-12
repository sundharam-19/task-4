def find_triplets(arr, target_sum):
    """
    Finds all unique triplets in arr that sum to target_sum.
    :param arr: List of integers
    :param target_sum: Target sum for the triplets
    :return: List of triplets (as tuples)
    """
    # Input validation
    if not isinstance(arr, list) or not all(isinstance(x, int) for x in arr):
        raise ValueError("arr must be a list of integers.")
    if not isinstance(target_sum, int):
        raise ValueError("target_sum must be an integer.")
    arr.sort()  # Sort the array for two-pointer approach
    triplets = set()  # Use set to avoid duplicates
    for i in range(len(arr) - 2):
        left, right = i + 1, len(arr) - 1
        while left < right:
            current_sum = arr[i] + arr[left] + arr[right]
            if current_sum == target_sum:
                triplets.add((arr[i], arr[left], arr[right]))
                left += 1
                right -= 1
            elif current_sum < target_sum:
                left += 1
            else:
                right -= 1
    return list(triplets)
# Example usage
if __name__ == "__main__":
    try:
        arr = [10,20,30,9]
        target_sum = 59
        result = find_triplets(arr, target_sum)
        if result:
            print(f"Triplets that sum to {target_sum}:")
            for triplet in result:
                print(triplet)
        else:
            print(f"No triplets found with sum {target_sum}.")
    except ValueError as e:
        print("Error:", e)
