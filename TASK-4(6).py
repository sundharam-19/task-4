# Program to create 3 lists and find duplicate lists among them
def find_duplicate_lists(lists):
    """
    Finds duplicate lists in a list of lists.
    Returns a list of tuples containing the indices of duplicates.
    """
    duplicates = []
    seen = {}
    for idx, lst in enumerate(lists):
        # Convert list to tuple (hashable) for comparison
        key = tuple(lst)
        if key in seen:
            duplicates.append((seen[key], idx))  # store index pairs
        else:
            seen[key] = idx
    return duplicates
#Create 3 lists
list1 = [1, 2, 3, 4]
list2 = [5, 6, 7]
list3 = [1, 2, 3, 4]  # duplicate of list1
#Store them in a master list
all_lists = [list1, list2, list3]
#Find duplicates
duplicate_pairs = find_duplicate_lists(all_lists)
#Display results
if duplicate_pairs:
    print("Duplicate lists found:")
    for pair in duplicate_pairs:
        print(f"List {pair[0] + 1} is duplicate of List {pair[1] + 1}")
else:
    print("No duplicate lists found.")