#weather_advice(sunny, rainy, windy, temperature):
    # Complete the function definition and place your implementation code here
   # "Wear sun cream."
    #"It's hot and sunny! Eat some ice cream."
    #"Carry an umbrella."
    #"It's windy! Hold onto your umbrella tightly." 
    #"Hold on to your hat." 
def weather_advice(sunny, rainy, windy, temperature):
    """
    Evaluates weather conditions and returns a list of advice strings.

    Returns:
    list: A list of advice strings based on the weather conditions.
    """
    # Predefined advice strings
    sun_cream_advice = "Wear sun cream."
    hot_and_sunny_advice = "It's hot and sunny! Eat some ice cream."
    umbrella_advice = "Carry an umbrella."
    windy_umbrella_advice = "It's windy! Hold onto your umbrella tightly."
    windy_hat_advice = "Hold on to your hat."

    advice = []

    if sunny:
        advice.append(sun_cream_advice)
        if temperature > 25:
            advice.append(hot_and_sunny_advice)
    if rainy:
        advice.append(umbrella_advice)
        if windy:
            advice.append(windy_umbrella_advice)
    if windy:
        advice.append(windy_hat_advice)

    return advice

if __name__ == "__main__":
    # Test 1
    expected = ["Wear sun cream.", "It's hot and sunny! Eat some ice cream."]
    actual = weather_advice(sunny=True, rainy=False, windy=False, temperature=30)
    if actual == expected:
        print(f"Test 1 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 1 failed! Expected: {expected}, Actual: {actual}")

    # Test 2
    expected = ["Carry an umbrella.", "It's windy! Hold onto your umbrella tightly.", "Hold on to your hat."]
    actual = weather_advice(sunny=False, rainy=True, windy=True, temperature=15)
    if actual == expected:
        print(f"Test 2 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 2 failed! Expected: {expected}, Actual: {actual}")

    # Test 3
    expected = ["Wear sun cream."]
    actual = weather_advice(sunny=True, rainy=False, windy=False, temperature=20)
    if actual == expected:
        print(f"Test 3 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 3 failed! Expected: {expected}, Actual: {actual}")

    # Test 4
    expected = ["Hold on to your hat."]
    actual = weather_advice(sunny=False, rainy=False, windy=True, temperature=10)
    if actual == expected:
        print(f"Test 4 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 4 failed! Expected: {expected}, Actual: {actual}")

    # Test 5
    expected = []
    actual = weather_advice(sunny=False, rainy=False, windy=False, temperature=15)
    if actual == expected:
        print(f"Test 5 passed! Expected: {expected}, Actual: {actual}")
    else:
        print(f"Test 5 failed! Expected: {expected}, Actual: {actual}")
