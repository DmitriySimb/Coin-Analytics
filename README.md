# Coin Analytics

## About the Project

This project is a small data processing pipeline written in Python using an object-oriented approach.

It works with simple coin toss data, but demonstrates a real workflow:

```text
reading → validation → analysis → prediction → report generation → logging
```

The goal of the project is to show how to structure code and build a small but complete analytical application.

---

## What the Program Does

1. Reads data from a CSV file  
2. Validates file structure and values  
3. Counts heads and tails  
4. Calculates probabilities  
5. Generates a random prediction  
6. Builds a report  
7. Saves the result to a file  
8. Logs all steps of execution  

---

## Input Data

File:

```text
data/data.csv
```

```csv
head,tail  
0,1  
1,0  
0,1  
1,0  
0,1  
0,1  
0,1  
1,0  
1,0  
0,1  
1,0  
```

Each row represents one coin toss:

`1,0` → heads  
`0,1` → tails  

---

## Example Output

File:

```text
output/report.txt
```

```text
Report:

We made 11 observations by tossing a coin: 6 were tails and 5 were heads.  
The probabilities are 54.55% and 45.45%, respectively.  
Our forecast is that the next 3 observations will be: 0 tail(s) and 3 head(s).
```

Note: prediction results change every run because they are randomly generated.

---

## Logging

All actions are written to:

```text
logs/analytics.log
```

Example:

```text
2025-04-29 08:47:03,383 Reading file: /coin_analytics/data/data.csv
2025-04-29 08:47:03,383 File successfully parsed: 11 rows
2025-04-29 08:47:03,384 Calculating counts of heads and tails
2025-04-29 08:47:03,384 Counts calculated: heads=5, tails=6
2025-04-29 08:47:03,384 Calculating fractions
2025-04-29 08:47:03,384 Fractions calculated: heads=0.4545, tails=0.5455
2025-04-29 08:47:03,384 Predicting 3 random observations
2025-04-29 08:47:03,384 Random prediction result: [[1, 0], [1, 0], [1, 0]]
2025-04-29 08:47:03,384 Saving file: /coin_analytics/output/report.txt
2025-04-29 08:47:03,384 File successfully saved
```

---

## Project Structure

```text
coin_analytics/  
├── config.py  
├── analytics.py  
├── main.py  
├── data/  
│   └── data.csv  
├── output/  
│   └── report.txt  
└── logs/  
    └── analytics.log  
```

---

## How to Run

```bash
python3 main.py
```

---

## Architecture

Main class: Research

Responsibilities:

- reading data
- validating input

Nested classes:

Calculations:

- counts heads and tails
- calculates probabilities

Analytics (inherits Calculations):

- generates predictions
- returns last observation
- saves report

---

## Skills Demonstrated

- Python basics (types, loops, functions)
- file I/O
- object-oriented programming
- nested classes
- inheritance
- data validation
- logging
- working with file paths
- modular code structure

---

## Purpose

This project demonstrates the transition from simple scripts to a structured application.

It shows how to organize code, separate logic, and build a basic data processing pipeline using only the Python standard library.
