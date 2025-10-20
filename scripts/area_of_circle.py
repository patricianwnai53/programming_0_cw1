#area_of_circle(radius):
    # Complete the function definition and place your implementation code here 
def area_of_circle(radius):
     """
     calculates the area of a circle
     """
     PI = 3.142
     area = PI * radius ** 2
     return area
    
    # PI = 3.142

if __name__ == "__main__":
    # Test 1
    expected = 153.958  # For radius = 7
    actual = area_of_circle(7)
    if round(actual, 3) == expected:  # Comparing rounded values to 3 decimal places
        print(f"Test 1 passed! Expected: {expected}, Actual: {round(actual, 3)}")
    else:
        print(f"Test 1 failed! Expected: {expected}, Actual: {round(actual, 3)}")

    # Test 2
    expected = 7855.0 # For radius = 50
    actual = area_of_circle(50)
    if round(actual, 3) == expected:
        print(f"Test 2 passed! Expected: {expected}, Actual: {round(actual, 3)}")
    else:
        print(f"Test 2 failed! Expected: {expected}, Actual: {round(actual, 3)}")

    # Test 3
    expected = 3.142  # For radius = 1
    actual = area_of_circle(1)
    if round(actual, 3) == expected:
        print(f"Test 3 passed! Expected: {expected}, Actual: {round(actual, 3)}")
    else:
        print(f"Test 3 failed! Expected: {expected}, Actual: {round(actual, 3)}")

    # Test 4
    expected = 0.0 # For radius = 0
    actual = area_of_circle(0)
    if round(actual, 3) == expected:  # Comparing rounded values to 1 decimal place
        print(f"Test 4 passed! Expected: {expected}, Actual: {round(actual, 3)}")
    else:
        print(f"Test 4 failed! Expected: {expected}, Actual: {round(actual, 3)}")
