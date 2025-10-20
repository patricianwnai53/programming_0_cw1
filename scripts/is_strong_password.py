#is_strong_password(password):
    # Complete the function definition and place your implementation code here 
def is_strong_password(password):
    """
    Evaluates the strength of a password based on specific criteria.

    A password is considered strong if it:
    - Has at least 8 characters
    - Contains at least one uppercase letter
    - Contains at least one lowercase letter
    - Contains at least one digit
    - Contains at least one special character: ! @ # $ % ^ & * ( )

    """
    if len(password) < 8:
        return False

    has_uppercase = any(char.isupper() for char in password)
    has_lowercase = any(char.islower() for char in password)
    has_digit = any(char.isdigit() for char in password)
    special_characters = "!@#$%^&*()"
    has_special = any(char in special_characters for char in password)

    return has_uppercase and has_lowercase and has_digit and has_special

if __name__ == "__main__":
    # Test 1
    test1 = "Strong1!"
    expected = True  # Strong password
    actual = is_strong_password(test1)

    if actual == expected:
        print(f"Test 1 passed! Password: '{test1}', Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 1 failed! Password: '{test1}', Expected: {expected}, Actual: {actual}")

    # Test 2
    test2 = "weak"
    expected = False  # Weak password
    actual = is_strong_password(test2)

    if actual == expected:
        print(f"Test 2 passed! Password: '{test2}', Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 2 failed! Password: '{test2}', Expected: {expected}, Actual: {actual}")

    # Test 3
    test3 = "NoSpecial8"
    expected = False  # Missing special character
    actual = is_strong_password(test3)

    if actual == expected:
        print(f"Test 3 passed! Password: '{test3}', Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 3 failed! Password: '{test3}', Expected: {expected}, Actual: {actual}")

    # Test 4
    test4 = "Short1!"
    expected = False  # Less than 8 characters
    actual = is_strong_password(test4)

    if actual == expected:
        print(f"Test 4 passed! Password: '{test4}', Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 4 failed! Password: '{test4}', Expected: {expected}, Actual: {actual}")

    # Test 5
    test5 = "ALLUPPER123!"
    expected = False  # No lowercase letters
    actual = is_strong_password(test5)

    if actual == expected:
        print(f"Test 5 passed! Password: '{test5}', Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 5 failed! Password: '{test5}', Expected: {expected}, Actual: {actual}")

    # Test 6
    test6 = "alllower123!"
    expected = False  # No uppercase letters
    actual = is_strong_password(test6)

    if actual == expected:
        print(f"Test 6 passed! Password: '{test6}', Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 6 failed! Password: '{test6}', Expected: {expected}, Actual: {actual}")

    # Test 7
    test7 = "StrongPass1!"
    expected = True  # Strong password
    actual = is_strong_password(test7)

    if actual == expected:
        print(f"Test 7 passed! Password: '{test7}', Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 7 failed! Password: '{test7}', Expected: {expected}, Actual: {actual}")

    # Test 8
    test8 = "NoSpecialChars123"
    expected = False  # Missing special character
    actual = is_strong_password(test8)

    if actual == expected:
        print(f"Test 8 passed! Password: '{test8}', Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 8 failed! Password: '{test8}', Expected: {expected}, Actual: {actual}")
