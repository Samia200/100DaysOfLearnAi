# Day 004 — Missing Values Detector

## Overview
A simple Python function that finds the positions of missing values (`None`) in a dataset.

## Machine Learning Concept
Data Preparation — Missing Data Detection.

## What Does It Do?
The `findMissingValue` function checks a dataset and returns a list of indexes where the value is `None`. It raises a `ValueError` if the dataset is empty or if it contains no missing values.

## Example

**Input:**
`[1, 2, None, 4, 5, None, 7]`

**Output:**
`[2, 5]`

## How It Works
1. Check that the dataset is not empty.
2. Go through each value and check whether it is `None`.
3. Store the index of every missing value.
4. Raise an error if no missing values were found; otherwise, return their indexes.

## How to Run

```bash
python main.py
```

## What I Learned
- How to detect missing values in a dataset.
- How to use indexes to identify where data is missing.
- Why checking for missing data is an important data preparation step.

**Day:** 004 / 100 Days of AI
