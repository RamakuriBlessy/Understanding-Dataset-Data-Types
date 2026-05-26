import pandas as pd
import numpy as np

df = pd.read_csv("titanic.csv")

print("First 5 Rows:")
print(df.head())

print("\nDataset Info:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nShape of Dataset:")
print(df.shape)

print("\nNumerical Columns:")
num_cols = df.select_dtypes(include=['int64', 'float64']).columns
print(num_cols)

print("\nCategorical Columns:")
cat_cols = df.select_dtypes(include=['object']).columns
print(cat_cols)

print("\nUnique Values in Categorical Columns:")
for col in cat_cols:
    print(f"{col}: {df[col].nunique()}")