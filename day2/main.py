def calculateMean(data):
    if len(data) == 0:
        raise ValueError("Dataset list is empty, cannot calculate mean.")
    if any(not isinstance(x, (int, float)) for x in data):
        raise ValueError("Dataset can only contain numbers.")
    mean = sum(data) / len(data)
    return mean

data = [40,50,70,80,90]
result = calculateMean(data)
print(f"The mean of the dataset is: {result}")
print(f"The sum of the dataset is: {sum(data)}")
print(f"The length of the dataset is: {len(data)}")
