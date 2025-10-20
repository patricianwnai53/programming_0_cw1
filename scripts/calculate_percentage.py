#calculate_percentage(part, total):
    # Complete the function definition and place your implementation code here 
def calculate_percentage(part, total):
    """
    Returns the percentage of 'part' with respect to 'total'.
    If total is zero, returns None to avoid division by zero.
    """
    if total == 0:
        return None 
    percentage = (part / total) * 100
    return percentage

if __name__ == "__main__":
    # Test case 1: Normal case
    part1, total1 = 30, 150
    expected = 20.0  # (30 / 150) * 100
    actual = calculate_percentage(part1, total1)

    if actual == expected:
        print(f"Test 1 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 1 failed! Expected: {expected}, Actual: {actual}")

    # Test case 2: Zero total (edge case)
    part2, total2 = 50, 0
    expected = None  # Division by zero
    actual = calculate_percentage(part2, total2)

    if actual == expected:
        print(f"Test 2 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 2 failed! Expected: {expected}, Actual: {actual}")

    # Test case 3: Zero part
    part3, total3 = 0, 150
    expected = 0.0  # (0 / 150) * 100
    actual = calculate_percentage(part3, total3)

    if actual == expected:
        print(f"Test 3 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 3 failed! Expected: {expected}, Actual: {actual}")

    # Test case 4: Large numbers
    part4, total4 = 500, 2000
    expected = 25.0  # (500 / 2000) * 100
    actual = calculate_percentage(part4, total4)

    if actual == expected:
        print(f"Test 4 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 4 failed! Expected: {expected}, Actual: {actual}")

    # Test case 5: Equal part and total
    part5, total5 = 100, 100
    expected = 100.0  # (100 / 100) * 100
    actual = calculate_percentage(part5, total5)

    if actual == expected:
        print(f"Test 5 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 5 failed! Expected: {expected}, Actual: {actual}")
