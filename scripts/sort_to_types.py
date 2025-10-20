#sort_to_types(arbitrary_ordered_types):
    # Complete the function definition and place your implementation code here 
def sort_by_type(arbitrary_ordered_types):
    """
    Sorts a list with elements of different types (strings, integers, and floats)
    such that strings come first, followed by integers, and then floats.
    """
    # Separate elements by their type
    strings = [item for item in arbitrary_ordered_types if isinstance(item, str)]
    integers = [item for item in arbitrary_ordered_types if isinstance(item, int)]
    floats = [item for item in arbitrary_ordered_types if isinstance(item, float)]
    
    # Combine elements in the desired order
    return strings + integers + floats
if __name__ == "__main__":
    # Test 1
    expected = ['banana', 'apple', 5, 42, 3.14, 2.71]
    actual = sort_by_type(['banana', 5, 3.14, 'apple', 42, 2.71])
    if actual == expected:
        print(f"Test 1 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 1 failed! Expected: {expected}, Actual: {actual}")

    # Test 2
    expected = ['apple', 'orange', 5, 1.23, 7.89]
    actual = sort_by_type([1.23, 'apple', 5, 'orange', 7.89])
    if actual == expected:
        print(f"Test 2 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 2 failed! Expected: {expected}, Actual: {actual}")

    # Test 3
    expected = ['grape', 'pear', 10, 0.5]
    actual = sort_by_type(['grape', 10, 0.5, 'pear'])
    if actual == expected:
        print(f"Test 3 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 3 failed! Expected: {expected}, Actual: {actual}")

    # Test 4
    expected = ['math', 'pi', 42, 3.14, 2.71]
    actual = sort_by_type([3.14, 2.71, 'math', 'pi', 42])
    if actual == expected:
        print(f"Test 4 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 4 failed! Expected: {expected}, Actual: {actual}")

    # Test 5
    expected = ['hello', 'world', 100, 0.1]
    actual = sort_by_type(['hello', 100, 'world', 0.1])
    if actual == expected:
        print(f"Test 5 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 5 failed! Expected: {expected}, Actual: {actual}")
