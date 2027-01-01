def count_unique_values(data):
    if len(data) == 0:
        raise ValueError("Dataset cannot be empty.")
    newData = set(data)
    result = len(newData)
    return result


grades = [15, 12, 11, 18, 12, 10, 18, 15]

print(count_unique_values(grades))