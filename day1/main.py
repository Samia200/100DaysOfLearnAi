def calculate_accuracy(predections, lables):
    #they are not the same length
    if len(predections) != len(lables):
        raise ValueError("The length of predictions and labels must be the same.")
    #this to check if the predection lable is empty
    if len(predections) == 0:
        raise ValueError("The predictions and labels cannot be empty.")
    correct = sum(a==p for a , p in zip(lables, predections))
    accuracy = correct / len(lables)
    return accuracy

labels = [1, 1, 1, 1, 0]
predictions = [1, 0, 0, 1, 1]
accuracy = calculate_accuracy(predictions, labels)
print(f"Accuracy: {accuracy*100:.2f}")