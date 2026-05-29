"""
================================================
  Task 1: Data Cleaning and Preprocessing
  Dataset: Netflix Movies and TV Shows
  Internship: DataX Labs - Data Analyst
================================================
"""
import pandas as pd
import numpy as np

# Load the dataset
df = pd.read_csv("netflix_titles.csv")

print("="*50)
print("  NETFLIX DATA CLEANING - DataX Labs")
print("="*50)
print(f"\nLoaded: {df.shape[0]} rows, {df.shape[1]} columns")
original_rows = df.shape[0]

# Step 2: Rename columns to lowercase
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
print("\nStep 2: Columns renamed to lowercase")

# Step 3: Fill missing values
print("\nMissing values before cleaning:")
print(df.isnull().sum())
df['director']     = df['director'].fillna("Unknown")
df['cast']         = df['cast'].fillna("Unknown")
df['country']      = df['country'].fillna("Unknown")
df['date_added']   = df['date_added'].fillna("Unknown")
df['title']        = df['title'].fillna("Unknown")
df['rating']       = df['rating'].fillna("NR")
df['duration']     = df['duration'].fillna("Unknown")
df['release_year'] = df['release_year'].fillna(0)
print("\nStep 3: Missing values filled")

# Step 4: Remove duplicates
before = len(df)
df = df.drop_duplicates(subset=['title', 'director', 'release_year'])
removed = before - len(df)
print(f"\nStep 4: Removed {removed} duplicates. Rows now: {len(df)}")

# Step 5: Standardize text values
df['country'] = df['country'].str.strip().str.title()
df['type']    = df['type'].str.strip().str.title()
df['rating']  = df['rating'].str.strip().str.upper()
df['title']   = df['title'].str.strip().str.title()
print("Step 5: Text standardized (Title Case, whitespace removed)")

# Step 6: Fix date format to dd-mm-yyyy
mask = df['date_added'] != 'Unknown'
df.loc[mask, 'date_added'] = pd.to_datetime(
    df.loc[mask, 'date_added'], errors='coerce'
).dt.strftime('%d-%m-%Y')
print("Step 6: Dates converted to dd-mm-yyyy")

# Step 7: Fix data types
df['release_year'] = pd.to_numeric(
    df['release_year'], errors='coerce'
).fillna(0).astype(int)
print("Step 7: release_year fixed to integer")

# Step 8: Save cleaned file
df.to_csv("netflix_cleaned.csv", index=False)
print("\nStep 8: Saved as netflix_cleaned.csv")

# Final Summary
print("\n" + "="*50)
print("  SUMMARY OF CHANGES")
print("="*50)
print(f"  Original rows      : {original_rows}")
print(f"  Duplicates removed : {removed}")
print(f"  Final rows         : {len(df)}")
print(f"  Columns renamed    : Yes (lowercase)")
print(f"  Missing values     : Filled with Unknown/0")
print(f"  Text standardized  : Yes (Title Case)")
print(f"  Date format        : dd-mm-yyyy")
print(f"  Data types fixed   : release_year to int")
print("="*50)
print("\nDone! Upload all files to GitHub.")
