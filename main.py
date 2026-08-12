def calculate_factorial(n):
    # Fails 0 and negative (returns 0 instead of 1 for 0)
    if n <= 0:
        return 0
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result
