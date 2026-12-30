def calculateMedian(data):
    if len(data)== 0:
        raise ValueError("The data list can't be empty.")
    if any(not isinstance(x, (int, float)) for x in data):
        raise ValueError("All elements in the data list must be numbers.")
    sorted_data = sorted(data)
    n = len(sorted_data)
    mid = n // 2
    if n % 2 == 0:
        median = (sorted_data[mid - 1] + sorted_data[mid]) / 2
    else:
        median = sorted_data[mid]
    return median



data = [3, 1, 4, 1, 5, 9, 2]
result = calculateMedian(data)
print(f"The median of the data is: {result}")