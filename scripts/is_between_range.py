#is_between_range(number, range):
    # Complete the function definition and place your implementation code here 
def is_between_range(number, range):
    """
    Checks if the number is inclusively within the given range.
    Returns True if the number is between or equal to the two range values, otherwise returns False.
    """
    lower, upper = range
    if lower <= number <= upper:
        return True
    else:
        return False


     
if __name__ == "__main__":
    # Test case 1: number is within the range
    number, range_ = 5, [1, 10]
    expected = True
    actual = is_between_range(number, range_)
    if actual == expected:
        print(f"Test case 1 passed! number = {number}, range = {range_}, Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test case 1 failed! number = {number}, range = {range_}, Expected: {expected}, Actual: {actual}")

    # Test case 2: number is equal to the upper limit of the range
    number, range_ = 50, [1, 50]
    expected = True
    actual = is_between_range(number, range_)
    if actual == expected:
        print(f"Test case 2 passed! number = {number}, range = {range_}, Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test case 2 failed! number = {number}, range = {range_}, Expected: {expected}, Actual: {actual}")

    # Test case 3: number is equal to the lower limit of the range
    number, range_ = 1, [1, 10]
    expected = True
    actual = is_between_range(number, range_)
    if actual == expected:
        print(f"Test case 3 passed! number = {number}, range = {range_}, Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test case 3 failed! number = {number}, range = {range_}, Expected: {expected}, Actual: {actual}")

    # Test case 4: number is below the range
    number, range_ = 0, [1, 10]
    expected = False
    actual = is_between_range(number, range_)
    if actual == expected:
        print(f"Test case 4 passed! number = {number}, range = {range_}, Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test case 4 failed! number = {number}, range = {range_}, Expected: {expected}, Actual: {actual}")

    # Test case 5: number is above the range
    number, range_ = 15, [1, 10]
    expected = False
    actual = is_between_range(number, range_)
    if actual == expected:
        print(f"Test case 5 passed! number = {number}, range = {range_}, Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test case 5 failed! number = {number}, range = {range_}, Expected: {expected}, Actual: {actual}")
