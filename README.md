# Task 1 – Data Cleaning and Preprocessing

**Internship:** DataX Labs – Data Analyst Internship
**Dataset:** Netflix Movies and TV Shows
**Tool:** Python (Pandas, NumPy)

---

## Objective
Clean a raw Netflix dataset containing missing values, duplicates, inconsistent text formats, and wrong date formats.

---

## Files
| File | Description |
|------|-------------|
| `netflix_titles.csv` | Raw dataset (with issues) |
| `netflix_cleaned.csv` | Cleaned dataset |
| `netflix_cleaning.py` | Python cleaning script |
| `README.md` | This file |
| `Interview_Answers.md` | Interview Q&A |

---

## Changes Made

### 1. Renamed Columns
- Converted all column headers to lowercase with underscores
- Example: `Show_Id` → `show_id`, `Date_Added` → `date_added`

### 2. Handled Missing Values
- Text columns (director, cast, country, title): filled with `"Unknown"`
- Rating: filled with `"NR"`
- `release_year`: filled with `0`
- Used `.isnull().sum()` to find missing values

### 3. Removed Duplicates
- Used `drop_duplicates()` on title + director + release_year
- Removed 2 duplicate rows (e.g. Dilwale, Mirzapur appeared twice)

### 4. Standardized Text
- Country names: Title Case (`south korea` → `South Korea`, `INDIA` → `India`)
- Rating: UPPERCASE (`nr` → `NR`)
- Title: Title Case and stripped whitespace

### 5. Fixed Date Format
- Converted all dates to `dd-mm-yyyy` format
- Used `pd.to_datetime()` and `.dt.strftime('%d-%m-%Y')`

### 6. Fixed Data Types
- `release_year` converted from float to integer

---

## Summary of Results
| Metric | Value |
|--------|-------|
| Original rows | 25 |
| Duplicates removed | 2 |
| Final rows | 23 |
| Missing values fixed | 6 |

---

## How to Run
```bash
pip install pandas numpy
python netflix_cleaning.py
```

*Submitted for DataX Labs Data Analyst Internship – Task 1*
