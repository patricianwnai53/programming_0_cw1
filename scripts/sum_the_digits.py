#sum_the_digits(number):
    # Complete the function definition and place your implementation code here 
def sum_the_digits(number):
    """
    Calculates the sum of the digits of a number.

    """
 
    return sum(int(digit) for digit in str(abs(number)))
  
if __name__ == "__main__":
    # Test 1: Positive number
    expected = 10  # 1 + 2 + 3 + 4 = 10
    actual = sum_the_digits(1234)
    if actual == expected:
        print(f"Test 1 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 1 failed! Expected: {expected}, Actual: {actual}")

    # Test 2: Negative number
    expected = 18  # 5 + 6 + 7 = 18
    actual = sum_the_digits(-567)
    if actual == expected:
        print(f"Test 2 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 2 failed! Expected: {expected}, Actual: {actual}")

    # Test 3: Single digit number
    expected = 5  # 5 = 5
    actual = sum_the_digits(5)
    if actual == expected:
        print(f"Test 3 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 3 failed! Expected: {expected}, Actual: {actual}")

    # Test 4: Zero
    expected = 0  # 0 = 0
    actual = sum_the_digits(0)
    if actual == expected:
        print(f"Test 4 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 4 failed! Expected: {expected}, Actual: {actual}")

    # Test 5: Large number
    expected = 45  # 9 + 8 + 7 + 6 + 5 + 4 + 3 + 2 + 1 = 45
    actual = sum_the_digits(987654321)
    if actual == expected:
        print(f"Test 5 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 5 failed! Expected: {expected}, Actual: {actual}")
