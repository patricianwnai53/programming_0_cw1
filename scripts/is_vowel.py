#is_vowel(character):
    # Complete the function definition and place your implementation code here 
def is_vowel(character):
    """
    Checks if a given character is a vowel.
    
    """
    vowels = "aeiouAEIOU"
    return character in vowels

if __name__ == "__main__":
    # Test 1
    character1 = 'a'
    expected = True  # 'a' is a vowel
    actual = is_vowel(character1)
    if actual == expected:
        print(f"Test 1 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 1 failed! Expected: {expected}, Actual: {actual}")
    
    # Test 2
    character2 = 'E'
    expected = True  # 'E' is a vowel
    actual = is_vowel(character2)
    if actual == expected:
        print(f"Test 2 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 2 failed! Expected: {expected}, Actual: {actual}")

    # Test 3
    character3 = 'b'
    expected = False  # 'b' is not a vowel
    actual = is_vowel(character3)
    if actual == expected:
        print(f"Test 3 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 3 failed! Expected: {expected}, Actual: {actual}")

    # Test 4
    character4 = 'Z'
    expected = False  # 'Z' is not a vowel
    actual = is_vowel(character4)
    if actual == expected:
        print(f"Test 4 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 4 failed! Expected: {expected}, Actual: {actual}")

    # Test 5
    character5 = 'i'
    expected = True  # 'i' is a vowel
    actual = is_vowel(character5)
    if actual == expected:
        print(f"Test 5 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 5 failed! Expected: {expected}, Actual: {actual}")

    # Test 6
    character6 = '1'
    expected = False  # '1' is not a vowel
    actual = is_vowel(character6)
    if actual == expected:
        print(f"Test 6 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 6 failed! Expected: {expected}, Actual: {actual}")

    # Test 7
    character7 = '@'
    expected = False  # '@' is not a vowel
    actual = is_vowel(character7)
    if actual == expected:
        print(f"Test 7 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 7 failed! Expected: {expected}, Actual: {actual}")
