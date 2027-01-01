# Day 005 — Unique Values Counter

## Overview

A simple Python project that finds the distinct values in a list and counts them.

## Machine Learning Concept

Data Exploration — Unique Values and Categorical Features.

## List vs Set

A **list** is ordered and can contain repeated values. A **set** stores only unique values and does not guarantee their order.

```python
values = ["cat", "dog", "cat"]
unique_values = set(values)  # {"cat", "dog"}
```

Sets are useful when exploring data because they quickly show which distinct values appear in a feature, such as the categories in a column. Counting unique values can help reveal unexpected labels or understand the variety in a dataset. Lists remain useful when order and repeated observations matter.

## What It Does

The function accepts a list, converts it to a set to remove duplicates, and returns the number of unique values.

## Example

**Input:**

```python
["red", "blue", "red", "green", "blue"]
```

**Unique values:**

```python
{"red", "blue", "green"}
```

**Output:**

```text
3
```

## How It Works

1. Start with a list that may contain repeated values.
2. Use `set()` to keep one occurrence of each value.
3. Use `len()` to count the unique values.

## How to Run

```bash
python3 main.py
```

## What I Learned

- Lists preserve order and allow duplicate values.
- Sets contain unique values and are useful for membership checks and deduplication.
- `set()` converts a list to a set, and `len()` counts its elements.
- Unique-value counts help inspect categorical data in machine learning datasets.

**Day:** 005 / 100 Days of AI
