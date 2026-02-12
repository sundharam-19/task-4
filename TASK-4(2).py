# Function to check if a number is prime
def is_prime(n):
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True
# Function to find and count prime numbers in a list
def find_primes_in_list(num_list):
    if not isinstance(num_list, list):
        raise TypeError("Input must be a list of integers.")
    primes = [num for num in num_list if isinstance(num, int) and is_prime(num)]
    return primes, len(primes)
try:
    numbers = [10, 501, 22, 37, 100, 999, 87,351]
    primes, count = find_primes_in_list(numbers)
    print("Prime numbers in the list:", primes)
    print("Total prime numbers:", count)
except Exception as e:
    print("Error:", e)