# Dataset Explorer

A beginner-friendly Python project built with **Pandas** that loads and explores CSV datasets.

---

## Features

- Load any CSV file
- Display dataset summary
- Show:
  - Dataset name
  - Number of rows
  - Number of columns
  - Data types
  - Missing values
  - Statistics
  - Unique values
  - Top 5 rows
  - Bottom 5 rows
- Column analysis
  - Value counts
  - Average
  - Minimum
  - Maximum
- Filtering
  - Salary > 50000
  - Department = IT
  - Age > 25
- Sorting
  - Name
  - Age
  - Salary
- Save filtered dataset as `filtered.csv`

---

## Folder Structure

```
Dataset_Explorer/
│
├── data/
│      students.csv
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

```bash
pip install -r requirements.txt
```

---

## Run

```bash
python main.py
```

---

## Technologies

- Python
- Pandas

---

## Learning Outcomes

- Reading CSV files
- DataFrame exploration
- Data filtering
- Data sorting
- Statistical analysis
- Handling missing values
- Saving CSV files