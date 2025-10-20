#multiply_subset(numbers, indices):
    # Complete the function definition and place your implementation code here 
def multiply_subset(numbers, indices):
    """
    Multiplies numbers from a list at specified indices.

    """
    product = 1
    try:
        for index in indices:
            product *= numbers[index]
        return product
    except IndexError:
        return None
if __name__ == "__main__":
    # Test 1
    numbers1 = [2, 3, 4, 5, 6, 7, 8]
    indices1 = [0, 2, 4]
    expected1 = 48  # 2 * 4 * 6 = 48
    actual1 = multiply_subset(numbers1, indices1)
    if actual1 == expected1:
        print(f"Test 1 passed! Expected: {expected1}, Actual: {actual1}")
    else:
        print(f"Test 1 failed! Expected: {expected1}, Actual: {actual1}")

    # Test 2
    numbers2 = [10, 20, 30, 40]
    indices2 = [1, 3]
    expected2 = 800  # 20 * 40 = 800
    actual2 = multiply_subset(numbers2, indices2)
    if actual2 == expected2:
        print(f"Test 2 passed! Expected: {expected2}, Actual: {actual2}")
    else:
        print(f"Test 2 failed! Expected: {expected2}, Actual: {actual2}")

    # Test 3
    numbers3 = [1, 2, 3, 4]
    indices3 = [0, 1, 5]  # Invalid index
    expected3 = None  # Expected to return None because index 5 is invalid
    actual3 = multiply_subset(numbers3, indices3)
    if actual3 == expected3:
        print(f"Test 3 passed! Expected: {expected3}, Actual: {actual3}")
    else:
        print(f"Test 3 failed! Expected: {expected3}, Actual: {actual3}")

    # Test 4
    numbers4 = [1.5, 2.5, 3.5]
    indices4 = [0, 2]
    expected4 = 5.25  # 1.5 * 3.5 = 5.25
    actual4 = multiply_subset(numbers4, indices4)
    if actual4 == expected4:
        print(f"Test 4 passed! Expected: {expected4}, Actual: {actual4}")
    else:
        print(f"Test 4 failed! Expected: {expected4}, Actual: {actual4}")

    # Test 5
    numbers5 = [2, -3, 4, -5]
    indices5 = [1, 3]
    expected5 = 15  # -3 * -5 = 15
    actual5 = multiply_subset(numbers5, indices5)
    if actual5 == expected5:
        print(f"Test 5 passed! Expected: {expected5}, Actual: {actual5}")
    else:
        print(f"Test 5 failed! Expected: {expected5}, Actual: {actual5}")
