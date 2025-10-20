#sum_perfect_squares(number):
    # Complete the function definition and place your implementation code here 
def sum_perfect_squares(number):
    """
    Sums the perfect squares of the form n^2 for numbers from 1 to 'number' inclusive.

    Returns:
    int: The sum of all perfect squares from 1^2 to number^2.
    """
    return sum(n**2 for n in range(1, number + 1))
if __name__ == "__main__":
    # Test 1
    expected = 30  # Sum of perfect squares up to 4: 1 + 4 + 9 + 16 = 30
    actual = sum_perfect_squares(4)  # Passing value
    if actual == expected:
        print(f"Test 1 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 1 failed! Expected: {expected}, Actual: {actual}")

    # Test 2
    expected = 1  # Sum of perfect squares up to 1: 1 = 1
    actual = sum_perfect_squares(1)  # Passing value
    if actual == expected:
        print(f"Test 2 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 2 failed! Expected: {expected}, Actual: {actual}")

    # Test 3
    expected = 55  # Sum of perfect squares up to 5: 1 + 4 + 9 + 16 + 25 = 55
    actual = sum_perfect_squares(5)  # Passing value
    if actual == expected:
        print(f"Test 3 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 3 failed! Expected: {expected}, Actual: {actual}")

    # Test 4
    expected = 385  # Sum of perfect squares up to 10: 1 + 4 + 9 + 16 + 25 + 36 + 49 + 64 + 81 + 100 = 385
    actual = sum_perfect_squares(10)  # Passing value
    if actual == expected:
        print(f"Test 4 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 4 failed! Expected: {expected}, Actual: {actual}")

    # Test 5
    expected = 14  # Sum of perfect squares up to 3: 1 + 4 + 9 = 14
    actual = sum_perfect_squares(3)  # Passing value
    if actual == expected:
        print(f"Test 5 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 5 failed! Expected: {expected}, Actual: {actual}")
