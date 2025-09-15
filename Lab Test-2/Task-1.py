import math

def is_prime(n: int) -> bool:
    """
    Check if a given integer is a prime number.

    A prime number is greater than 1 and divisible only by 1 and itself.
    The algorithm checks:
      - Directly handles small numbers (≤ 3).
      - Excludes multiples of 2 and 3.
      - Tests potential factors of the form 6k ± 1 up to √n.

    Args:
        n (int): The integer to test for primality.

    Returns:
        bool: True if n is prime, False otherwise.
    """
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False

    limit = math.isqrt(n)
    factor = 5
    while factor <= limit:
        if n % factor == 0 or n % (factor + 2) == 0:
            return False
        factor += 6
    return True


# --- Main Program ---
if __name__ == "__main__":
    num = int(input("Enter a number: "))
    print(is_prime(num))

