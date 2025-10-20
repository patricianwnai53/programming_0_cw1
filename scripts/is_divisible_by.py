#is_divisible_by(number, denominators):
    # Complete the function definition and place your implementation code here 
def is_divisible_by(number, denominators):

    """
    Checks if the number is perfectly divisible by each element in the list of denominators.
    Returns True if the number is divisible by all elements, otherwise returns False.
    """
    for denom in denominators:
        if number % denom != 0:
            return False
    return True
    
if __name__ == "__main__":
    # Your test code for the function goes here

    # Test case 1: 12 is divisible by both 3 and 4
    number, denominators = 12, [3, 4]
    expected = True
    actual = is_divisible_by(number, denominators)
    if actual == expected:
        print(f"Test case 1 passed! number = {number}, denominators = {denominators}, Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test case 1 failed! number = {number}, denominators = {denominators}, Expected: {expected}, Actual: {actual}")

    # Test case 2: 10 is not divisible by 3 (fails the divisibility test for 3)
    number, denominators = 10, [3, 5]
    expected = False
    actual = is_divisible_by(number, denominators)
    if actual == expected:
        print(f"Test case 2 passed! number = {number}, denominators = {denominators}, Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test case 2 failed! number = {number}, denominators = {denominators}, Expected: {expected}, Actual: {actual}")

    # Test case 3: 20 is divisible by both 2 and 5
    number, denominators = 20, [2, 5]
    expected = True
    actual = is_divisible_by(number, denominators)
    if actual == expected:
        print(f"Test case 3 passed! number = {number}, denominators = {denominators}, Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test case 3 failed! number = {number}, denominators = {denominators}, Expected: {expected}, Actual: {actual}")

    # Test case 4: 25 is divisible by 5 but not by 3
    number, denominators = 25, [5, 3]
    expected = False
    actual = is_divisible_by(number, denominators)
    if actual == expected:
        print(f"Test case 4 passed! number = {number}, denominators = {denominators}, Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test case 4 failed! number = {number}, denominators = {denominators}, Expected: {expected}, Actual: {actual}")

    # Test case 5: 36 is divisible by 3, 4, and 6
    number, denominators = 36, [3, 4, 6]
    expected = True
    actual = is_divisible_by(number, denominators)
    if actual == expected:
        print(f"Test case 5 passed! number = {number}, denominators = {denominators}, Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test case 5 failed! number = {number}, denominators = {denominators}, Expected: {expected}, Actual: {actual}")
