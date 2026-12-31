def findMissingValue(data):
    if len(data) == 0:
        raise ValueError("Dataasets cannot be empty")
    missingIndex = []
    for i in range(len(data)):
        if data[i] is None:
            missingIndex.append(i)
    if len(missingIndex) == 0:
        raise ValueError("No missing values found in the dataset")
    return missingIndex
main_data = [1, 2, None, 4, 5, None, 7]
print(findMissingValue(main_data))