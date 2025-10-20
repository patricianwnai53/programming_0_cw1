#is_even(number):
    # Complete the function definition and place your implementation code here 
def is_even(number):
    """
    Checks if a number is even.

    """
    return number % 2 == 0
if __name__ == "__main__":
    # Test case 1: Positive even number
    number = 10
    expected = True
    actual = is_even(number)
    if actual == expected:
        print(f"Test case 1 passed! Number = {number}, Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test case 1 failed! Number = {number}, Expected: {expected}, Actual: {actual}")

    # Test case 2: Positive odd number
    number = 9
    expected = False
    actual = is_even(number)
    if actual == expected:
        print(f"Test case 2 passed! Number = {number}, Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test case 2 failed! Number = {number}, Expected: {expected}, Actual: {actual}")

    # Test case 3: Zero (edge case)
    number = 0
    expected = True
    actual = is_even(number)
    if actual == expected:
        print(f"Test case 3 passed! Number = {number}, Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test case 3 failed! Number = {number}, Expected: {expected}, Actual: {actual}")

    # Test case 4: Negative even number
    number = -4
    expected = True
    actual = is_even(number)
    if actual == expected:
        print(f"Test case 4 passed! Number = {number}, Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test case 4 failed! Number = {number}, Expected: {expected}, Actual: {actual}")

    # Test case 5: Negative odd number
    number = -7
    expected = False
    actual = is_even(number)
    if actual == expected:
        print(f"Test case 5 passed! Number = {number}, Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test case 5 failed! Number = {number}, Expected: {expected}, Actual: {actual}")
