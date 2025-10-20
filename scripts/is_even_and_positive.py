#is_even_and_positive(number):
    # Complete the function definition and place your implementation code here 
def is_even_and_positive(number):
    """
    Checks if a number is both even and positive.
    
    """
    return number > 0 and number % 2 == 0

if __name__ == "__main__":
    # Test case 1: Positive even number
    number = 4
    expected = True
    actual = is_even_and_positive(number)
    print(f"Number: {number}, Expected: {expected}, Actual: {actual}")
    print("Test passed!\n" if actual == expected else "Test failed!\n")

    # Test case 2: Negative even number
    number = -2
    expected = False
    actual = is_even_and_positive(number)
    print(f"Number: {number}, Expected: {expected}, Actual: {actual}")
    print("Test passed!\n" if actual == expected else "Test failed!\n")

    # Test case 3: Zero (not positive)
    number = 0
    expected = False
    actual = is_even_and_positive(number)
    print(f"Number: {number}, Expected: {expected}, Actual: {actual}")
    print("Test passed!\n" if actual == expected else "Test failed!\n")

    # Test case 4: Positive odd number
    number = 5
    expected = False
    actual = is_even_and_positive(number)
    print(f"Number: {number}, Expected: {expected}, Actual: {actual}")
    print("Test passed!\n" if actual == expected else "Test failed!\n")

    # Test case 5: Negative odd number
    number = -7
    expected = False
    actual = is_even_and_positive(number)
    print(f"Number: {number}, Expected: {expected}, Actual: {actual}")
    print("Test passed!\n" if actual == expected else "Test failed!\n")

    # Test case 6: Another positive even number
    number = 8
    expected = True
    actual = is_even_and_positive(number)
    print(f"Number: {number}, Expected: {expected}, Actual: {actual}")
    print("Test passed!\n" if actual == expected else "Test failed!\n")
