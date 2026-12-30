# Day 003 — Median Calculator

## Overview
A simple Python function that calculates the median of a numerical dataset.

## Machine Learning Concept
Descriptive Statistics — Median and Central Tendency.

## What is the Median?

The median is the middle value of a dataset after sorting its elements.

For an odd number of elements, the median is the middle value.

For an even number of elements, the median is the average of the two middle values.

## Examples

**Odd dataset:**

Input: `[9, 2, 5, 1, 7]`

Sorted: `[1, 2, 5, 7, 9]`

Output: `5`

**Even dataset:**

Input: `[8, 2, 6, 4]`

Sorted: `[2, 4, 6, 8]`

Output: `5.0`

## How It Works

1. Validate that the dataset is not empty.
2. Check that all elements are numerical.
3. Sort the dataset.
4. Determine whether the number of elements is odd or even.
5. Return the middle value or the average of the two middle values.

## How to Run

```bash
python main.py
```

## What I Learned

- How to sort numerical datasets using `sorted()`.
- How Python indexing works.
- Why median is useful when dealing with outliers.

**Day:** 003 / 100 Days of AI