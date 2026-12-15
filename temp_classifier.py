def temp_ranges():
    """
    Returns a dictionary of temperature ranges for different categories.
    """
    return {
        "cold": (-float('inf'), 0),
        "cool": (0, 15),
        "mild": (15, 25),
        "warm": (25, 35),
        "hot": (35, float('inf'))
    }
temp_input = float(input("Enter the temperature in Celsius: "))
def classify_temperature(temp):
    """
    Classifies the given temperature into one of the predefined categories.
    
    Parameters:
    temp (float): The temperature in Celsius to classify.
    
    Returns:
    str: The category of the temperature.
    """
    ranges = temp_ranges()
    for category, (lower, upper) in ranges.items():
        if lower < temp <= upper:
            return category
    return "unknown"

print(f"The temperature is classified as: {classify_temperature(temp_input)}")