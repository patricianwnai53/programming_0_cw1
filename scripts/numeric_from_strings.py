#numeric_from_strings(list_of_strings):
    # Complete the function definition and place your implementation code here 
def numeric_from_strings(list_of_strings):

    """
    Converts a list of strings representing digits ('zero' to 'nine') into a single integer.
    """
    # Dictionary to map string numbers to digits
    num_dict = {
        'zero': '0',
        'one': '1',
        'two': '2',
        'three': '3',
        'four': '4',
        'five': '5',
        'six': '6',
        'seven': '7',
        'eight': '8',
        'nine': '9'
    }
    
    # Convert each string in the list to its corresponding digit and join them
    result = ''.join(num_dict[number] for number in list_of_strings)
    
    return int(result)
if __name__ == "__main__":
    # Test 1
    expected = 10290  # 'one' + 'zero' + 'two' + 'nine' + 'zero' = 10290
    actual = numeric_from_strings(['one', 'zero', 'two', 'nine', 'zero'])  # Passing a list
    if actual == expected:
        print(f"Test 1 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 1 failed! Expected: {expected}, Actual: {actual}")

    # Test 2
    expected = 0  # 'zero' + 'zero' + 'zero' = 0
    actual = numeric_from_strings(['zero', 'zero', 'zero'])  # Passing a list
    if actual == expected:
        print(f"Test 2 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 2 failed! Expected: {expected}, Actual: {actual}")

    # Test 3
    expected = 345  # 'three' + 'four' + 'five' = 345
    actual = numeric_from_strings(['three', 'four', 'five'])  # Passing a list
    if actual == expected:
        print(f"Test 3 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 3 failed! Expected: {expected}, Actual: {actual}")

    # Test 4
    expected = 999  # 'nine' + 'nine' + 'nine' = 999
    actual = numeric_from_strings(['nine', 'nine', 'nine'])  # Passing a list
    if actual == expected:
        print(f"Test 4 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 4 failed! Expected: {expected}, Actual: {actual}")

    # Test 5
    expected = 1111  # 'one' + 'one' + 'one' + 'one' = 1111
    actual = numeric_from_strings(['one', 'one', 'one', 'one'])  # Passing a list
    if actual == expected:
        print(f"Test 5 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 5 failed! Expected: {expected}, Actual: {actual}")
