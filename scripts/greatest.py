#greatest(a, b, c):
    # Complete the function definition and place your implementation code here 
def greatest(a, b, c):
    """
    Finds and returns the greatest of three numbers.
    """
    return max(a, b, c)

if __name__ == "__main__":
    # Test case 1: Normal case
    num1, num2, num3 = 5, 12, 8
    expected = 12
    actual = greatest(num1, num2, num3)
    if actual == expected:
        print(f"Test case 1 passed! num1 = {num1}, num2 = {num2}, num3 = {num3}, Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test case 1 failed! num1 = {num1}, num2 = {num2}, num3 = {num3}, Expected: {expected}, Actual: {actual}")

    # Test case 2: All negative numbers
    num1, num2, num3 = -5, -12, -8
    expected = -5
    actual = greatest(num1, num2, num3)
    if actual == expected:
        print(f"Test case 2 passed! num1 = {num1}, num2 = {num2}, num3 = {num3}, Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test case 2 failed! num1 = {num1}, num2 = {num2}, num3 = {num3}, Expected: {expected}, Actual: {actual}")

    # Test case 3: Mixed numbers
    num1, num2, num3 = -5, 0, 10
    expected = 10
    actual = greatest(num1, num2, num3)
    if actual == expected:
        print(f"Test case 3 passed! num1 = {num1}, num2 = {num2}, num3 = {num3}, Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test case 3 failed! num1 = {num1}, num2 = {num2}, num3 = {num3}, Expected: {expected}, Actual: {actual}")

    # Test case 4: Duplicate greatest numbers
    num1, num2, num3 = 10, 10, 8
    expected = 10
    actual = greatest(num1, num2, num3)
    if actual == expected:
        print(f"Test case 4 passed! num1 = {num1}, num2 = {num2}, num3 = {num3}, Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test case 4 failed! num1 = {num1}, num2 = {num2}, num3 = {num3}, Expected: {expected}, Actual: {actual}")

    # Test case 5: All numbers are the same
    num1, num2, num3 = 7, 7, 7
    expected = 7
    actual = greatest(num1, num2, num3)
    if actual == expected:
        print(f"Test case 5 passed! num1 = {num1}, num2 = {num2}, num3 = {num3}, Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test case 5 failed! num1 = {num1}, num2 = {num2}, num3 = {num3}, Expected: {expected}, Actual: {actual}")
