
import pandas as pd

# Load dataset
df = pd.read_csv("sample_dataset.csv")

print("Original Dataset:")
print(df)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Fill missing values
df["Age"] = df["Age"].fillna(df["Age"].mean())

# Remove duplicates
df = df.drop_duplicates()

# Select numeric columns
numeric_df = df.select_dtypes(include=['int64', 'float64'])

print("\nCleaned Dataset:")
print(df)

print("\nNumeric Columns:")
print(numeric_df)
