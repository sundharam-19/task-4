# Program to find all ways to make Rs.10 using Rs.1, Rs.2, Rs.5, and Rs.10 coins

def find_combinations(target):
    solutions = []
    # Loop over possible counts of each coin
    for c10 in range(target // 10 + 1):  # Rs.10 coins
        for c5 in range(target // 5 + 1):  # Rs.5 coins
            for c2 in range(target // 2 + 1):  # Rs.2 coins
                for c1 in range(target + 1):  # Rs.1 coins
                    total = c10 * 10 + c5 * 5 + c2 * 2 + c1 * 1
                    if total == target: #For each combination, we check if the total equals ₹10
                        solutions.append((c10, c5, c2, c1))
    return solutions
if __name__ == "__main__":
    target_amount = 10
    combinations = find_combinations(target_amount)
    # Display results
    print(f"Total ways to make Rs.{target_amount}: {len(combinations)}\n")
    print("Format: (Rs.10 coins, Rs.5 coins, Rs.2 coins, Rs.1 coins)")
    for combo in combinations: #Valid combinations are stored in a list and printed.
        print(combo)