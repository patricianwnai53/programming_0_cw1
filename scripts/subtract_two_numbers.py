#subtract_two_numbers(m, n):
    # Complete the function definition and place your implementation code here 
def subtract_two_numbers(m, n):
    """
    Subtracts the second number n from the first number m.
    
    Returns:
    int or float: The result of m - n.
    """
    return m - n
if __name__ == "__main__":
    # Test 1
    expected = 6  # 10 - 4 = 6
    actual = subtract_two_numbers(10, 4)  # Passing values
    if actual == expected:
        print(f"Test 1 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 1 failed! Expected: {expected}, Actual: {actual}")

    # Test 2
    expected = -5  # 15 - 20 = -5
    actual = subtract_two_numbers(15, 20)  # Passing values
    if actual == expected:
        print(f"Test 2 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 2 failed! Expected: {expected}, Actual: {actual}")

    # Test 3
    expected = 5.0  # 7.5 - 2.5 = 5.0
    actual = subtract_two_numbers(7.5, 2.5)  # Passing values
    if actual == expected:
        print(f"Test 3 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 3 failed! Expected: {expected}, Actual: {actual}")

    # Test 4
    expected = -5  # -8 - (-3) = -5
    actual = subtract_two_numbers(-8, -3)  # Passing values
    if actual == expected:
        print(f"Test 4 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 4 failed! Expected: {expected}, Actual: {actual}")

    # Test 5
    expected = -5  # 0 - 5 = -5
    actual = subtract_two_numbers(0, 5)  # Passing values
    if actual == expected:
        print(f"Test 5 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 5 failed! Expected: {expected}, Actual: {actual}")
