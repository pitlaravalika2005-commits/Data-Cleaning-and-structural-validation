# 📊 Data Cleaning Script

# Step 1: Import library
import pandas as pd

# Step 2: Load dataset
df = pd.read_csv("raw_data.csv")

print("🔹 Original Data:")
print(df)

# Step 3: Check dataset info
print("\n🔹 Dataset Info:")
print(df.info())

# Step 4: Check missing values
print("\n🔹 Missing Values:")
print(df.isnull().sum())

# Step 5: Check duplicates
print("\n🔹 Duplicate Rows:", df.duplicated().sum())

# -------------------------------
# ✅ DATA CLEANING
# -------------------------------

# Step 6: Remove duplicate rows
df = df.drop_duplicates()

# Step 7: Handle missing values

# Fill Age with mean
if 'Age' in df.columns:
    df['Age'] = df['Age'].fillna(df['Age'].mean())

# Fill Name with "Unknown"
if 'Name' in df.columns:
    df['Name'] = df['Name'].fillna("Unknown")

# Step 8: Convert Date column
if 'Date' in df.columns:
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

# Step 9: Clean column names
df.columns = df.columns.str.strip().str.lower()

# -------------------------------
# ✅ STRUCTURAL VALIDATION
# -------------------------------

print("\n🔹 Cleaned Dataset Info:")
print(df.info())

print("\n🔹 Missing Values After Cleaning:")
print(df.isnull().sum())

print("\n🔹 Final Cleaned Data:")
print(df)

# Step 10: Save cleaned data
df.to_csv("cleaned_data.csv", index=False)

print("\n✅ Data cleaning completed! File saved as 'cleaned_data.csv'")

























