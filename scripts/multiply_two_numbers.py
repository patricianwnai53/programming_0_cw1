#multiply_two_numbers(m, n):
    # Complete the function definition and place your implementation code here 
def multiply_two_numbers(m, n):
   """
   Multiplies two numbers and returns the product
   """
   return m * n

if __name__ == "__main__":
    # Test 1
    m, n = 4, 6
    expected1 = 24  # 4 * 6 = 24
    actual1 = multiply_two_numbers(m, n)
    if actual1 == expected1:
        print(f"Test 1 passed! Expected: {expected1}, Actual: {actual1}")
    else:
        print(f"Test 1 failed! Expected: {expected1}, Actual: {actual1}")

    # Test 2
    m, n = 0, 10
    expected2 = 0  # 0 * 10 = 0
    actual2 = multiply_two_numbers(m, n)
    if actual2 == expected2:
        print(f"Test 2 passed! Expected: {expected2}, Actual: {actual2}")
    else:
        print(f"Test 2 failed! Expected: {expected2}, Actual: {actual2}")

    # Test 3
    m, n = -3, 7
    expected3 = -21  # -3 * 7 = -21
    actual3 = multiply_two_numbers(m, n)
    if actual3 == expected3:
        print(f"Test 3 passed! Expected: {expected3}, Actual: {actual3}")
    else:
        print(f"Test 3 failed! Expected: {expected3}, Actual: {actual3}")

    # Test 4
    m, n = -5, -8
    expected4 = 40  # -5 * -8 = 40
    actual4 = multiply_two_numbers(m, n)
    if actual4 == expected4:
        print(f"Test 4 passed! Expected: {expected4}, Actual: {actual4}")
    else:
        print(f"Test 4 failed! Expected: {expected4}, Actual: {actual4}")

    # Test 5
    m, n = 2.5, 4
    expected5 = 10.0  # 2.5 * 4 = 10.0
    actual5 = multiply_two_numbers(m, n)
    if actual5 == expected5:
        print(f"Test 5 passed! Expected: {expected5}, Actual: {actual5}")
    else:
        print(f"Test 5 failed! Expected: {expected5}, Actual: {actual5}")
