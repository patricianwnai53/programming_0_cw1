#adds(p1, p2):
    # Complete the function definition and place your implementation code here 
def adds(p1, p2):
    """
    adds and returns list vectors

    """
    
    if len(p1) != len(p2):
        return None
    return [p1[i] + p2[i] for i in range(len(p1))]
   
    
if __name__ == "__main__":
    # Test case 1
    p1 = [5, 7, 3]
    p2 = [2, -1, 4]
    expected = [7, 6, 7]  # Adding [5+2, 7-1, 3+4]
    actual = adds(p1, p2)

    if actual == expected:
        print(f"Test 1 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 1 failed! Expected: {expected}, Actual: {actual}")

    # Test case 2: Different sizes
    p3 = [1, 2]
    p4 = [3, 4, 5]
    expected = [4, 6, 5]  # Adding [1+3, 2+4, 0+5] (assuming extra elements are treated as 0)
    actual = adds(p3, p4)

    if actual == expected:
        print(f"Test 2 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 2 failed! Expected: {expected}, Actual: {actual}")
