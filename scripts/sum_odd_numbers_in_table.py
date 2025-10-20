#sum_odd_numbers_in_table(n):
    # Complete the function definition and place your implementation code here 
def sum_odd_numbers_in_table(n):
    """
    Sums the odd numbers in the multiplication table up to n x n.
    """
    total_sum = 0
    for i in range(1, n + 1):  # Outer loop for the first number
        for j in range(1, n + 1):  # Inner loop for the second number
            product = i * j
            if product % 2 != 0:  # Check if the product is odd
                total_sum += product
    return total_sum

if __name__ == "__main__":
    # Test 1
    expected = 16  # For n = 3
    actual = sum_odd_numbers_in_table(3)
    if actual == expected:
        print(f"Test 1 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 1 failed! Expected: {expected}, Actual: {actual}")

    # Test 2
    expected = 81 # For n = 5
    actual = sum_odd_numbers_in_table(5)
    if actual == expected:
        print(f"Test 2 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 2 failed! Expected: {expected}, Actual: {actual}")

    # Test 3
    expected = 1  # For n = 1
    actual = sum_odd_numbers_in_table(1)
    if actual == expected:
        print(f"Test 3 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 3 failed! Expected: {expected}, Actual: {actual}")

    # Test 4
    expected = 16 # For n = 4
    actual = sum_odd_numbers_in_table(4)
    if actual == expected:
        print(f"Test 4 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 4 failed! Expected: {expected}, Actual: {actual}")

    # Test 5
    expected = 1 # For n = 2
    actual = sum_odd_numbers_in_table(2)
    if actual == expected:
        print(f"Test 5 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 5 failed! Expected: {expected}, Actual: {actual}")
