#is_monotonic(string_of_digits):
    # Complete the function definition and place your implementation code here 
def is_monotonic(string_of_digits):
    """
    Checks if a string of digits follows a monotonic pattern (increasing or decreasing).
    
    """
    if not string_of_digits.isdigit() or len(string_of_digits) < 2:
        return False  # Not valid if non-numeric or too short
    
    is_increasing = all(string_of_digits[i] <= string_of_digits[i + 1] for i in range(len(string_of_digits) - 1))
    is_decreasing = all(string_of_digits[i] >= string_of_digits[i + 1] for i in range(len(string_of_digits) - 1))
    
    return is_increasing or is_decreasing
    
if __name__ == "__main__":
    # Test 1
    test1 = "22456"
    expected = True  # Monotonically Increasing
    actual = is_monotonic(test1)

    if actual == expected:
        print(f"Test 1 passed! String of digits: '{test1}', Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 1 failed! String of digits: '{test1}', Expected: {expected}, Actual: {actual}")

    # Test 2
    test2 = "66521"
    expected = True  # Monotonically Decreasing
    actual = is_monotonic(test2)

    if actual == expected:
        print(f"Test 2 passed! String of digits: '{test2}', Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 2 failed! String of digits: '{test2}', Expected: {expected}, Actual: {actual}")

    # Test 3
    test3 = "98612"
    expected = False  # Non-Monotonic
    actual = is_monotonic(test3)

    if actual == expected:
        print(f"Test 3 passed! String of digits: '{test3}', Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 3 failed! String of digits: '{test3}', Expected: {expected}, Actual: {actual}")

    # Test 4
    test4 = "123456"
    expected = True  # Monotonically Increasing
    actual = is_monotonic(test4)

    if actual == expected:
        print(f"Test 4 passed! String of digits: '{test4}', Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 4 failed! String of digits: '{test4}', Expected: {expected}, Actual: {actual}")

    # Test 5
    test5 = "54321"
    expected = True  # Monotonically Decreasing
    actual = is_monotonic(test5)

    if actual == expected:
        print(f"Test 5 passed! String of digits: '{test5}', Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 5 failed! String of digits: '{test5}', Expected: {expected}, Actual: {actual}")

    # Test 6
    test6 = "11111"
    expected = True  # Constant, considered Monotonic
    actual = is_monotonic(test6)

    if actual == expected:
        print(f"Test 6 passed! String of digits: '{test6}', Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 6 failed! String of digits: '{test6}', Expected: {expected}, Actual: {actual}")

    # Test 7
    test7 = "1a345"
    expected = False  # Contains non-numeric character
    actual = is_monotonic(test7)

    if actual == expected:
        print(f"Test 7 passed! String of digits: '{test7}', Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 7 failed! String of digits: '{test7}', Expected: {expected}, Actual: {actual}")
