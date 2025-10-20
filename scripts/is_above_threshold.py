#is_above_threshold(number, threshold):
    # Complete the function definition and place your implementation code here 
def is_above_threshold(number, threshold):
    """
    Takes a number and a threshold, and returns 1 if the number is greater than
    the threshold, otherwise returns 0.
    """
    if number > threshold:
        return 1
    else:
        return 0

if __name__ == "__main__":
    # Test case 1: number is greater than threshold
    number, threshold = 15, 10
    expected = 1
    actual = is_above_threshold(number, threshold)
    if actual == expected:
        print(f"Test case 1 passed! number = {number}, threshold = {threshold}, Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test case 1 failed! number = {number}, threshold = {threshold}, Expected: {expected}, Actual: {actual}")

    # Test case 2: number is equal to the threshold
    number, threshold = 10, 10
    expected = 0
    actual = is_above_threshold(number, threshold)
    if actual == expected:
        print(f"Test case 2 passed! number = {number}, threshold = {threshold}, Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test case 2 failed! number = {number}, threshold = {threshold}, Expected: {expected}, Actual: {actual}")

    # Test case 3: number is less than threshold
    number, threshold = 5, 10
    expected = 0
    actual = is_above_threshold(number, threshold)
    if actual == expected:
        print(f"Test case 3 passed! number = {number}, threshold = {threshold}, Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test case 3 failed! number = {number}, threshold = {threshold}, Expected: {expected}, Actual: {actual}")

    # Test case 4: number is much greater than the threshold
    number, threshold = 100, 50
    expected = 1
    actual = is_above_threshold(number, threshold)
    if actual == expected:
        print(f"Test case 4 passed! number = {number}, threshold = {threshold}, Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test case 4 failed! number = {number}, threshold = {threshold}, Expected: {expected}, Actual: {actual}")

    # Test case 5: threshold is negative and number is positive
    number, threshold = 7, -5
    expected = 1
    actual = is_above_threshold(number, threshold)
    if actual == expected:
        print(f"Test case 5 passed! number = {number}, threshold = {threshold}, Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test case 5 failed! number = {number}, threshold = {threshold}, Expected: {expected}, Actual: {actual}")
