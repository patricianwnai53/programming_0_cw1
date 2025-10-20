#divide_two_numbers(m, n):
    # Complete the function definition and place your implementation code here 
def divide_two_numbers(m, n):
    """
    Divides two numbers and returns the quotient.
    Returns "NAN" if the denominator is zero.
    """
    if n == 0:
        return "NAN"
    return m / n

if __name__ == "__main__":
    # Test case 1: Normal division
    numerator1, denominator1 = 10, 2
    expected = 5.0
    actual = divide_two_numbers(numerator1, denominator1)

    if actual == expected:
        print(f"Test 1 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 1 failed! Expected: {expected}, Actual: {actual}")

    # Test case 2: Division by zero
    numerator2, denominator2 = 10, 0
    expected = None  # NAN or None depending on implementation
    actual = divide_two_numbers(numerator2, denominator2)

    if actual == expected:
        print(f"Test 2 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 2 failed! Expected: {expected}, Actual: {actual}")

    # Test case 3: Zero numerator
    numerator3, denominator3 = 0, 5
    expected = 0.0
    actual = divide_two_numbers(numerator3, denominator3)

    if actual == expected:
        print(f"Test 3 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 3 failed! Expected: {expected}, Actual: {actual}")

    # Test case 4: Negative numbers
    numerator4, denominator4 = -10, 2
    expected = -5.0
    actual = divide_two_numbers(numerator4, denominator4)

    if actual == expected:
        print(f"Test 4 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 4 failed! Expected: {expected}, Actual: {actual}")

    # Test case 5: Fractional result
    numerator5, denominator5 = 7, 3
    expected = 7 / 3  # 2.333...
    actual = divide_two_numbers(numerator5, denominator5)

    if round(actual, 3) == round(expected, 3):
        print(f"Test 5 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 5 failed! Expected: {expected}, Actual: {actual}")
