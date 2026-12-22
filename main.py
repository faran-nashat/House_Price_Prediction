import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Load housing dataset
file_path = Path(__file__).with_name("house_data.csv")
df = pd.read_csv(file_path)

# Display dataset
print("--- HOUSING DATASET ---")
print(df.head())

# Dataset information
print("\n--- DATASET INFORMATION ---")
print("Shape:", df.shape)
print("\nData Types:")
print(df.dtypes)

# Statistical summary
print("\n--- STATISTICAL SUMMARY ---")
print(df.describe())

# Check missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# Check duplicate rows
print("\nDuplicate Rows:", df.duplicated().sum())

# Clean dataset
df = df.drop_duplicates()
df = df.dropna()

print("\n--- CLEANED DATA ---")
print("Remaining Rows:", len(df))
print("Data cleaning completed!")

# Feature correlation with house price
print("\n--- FEATURE CORRELATION WITH PRICE ---")
correlation = df.corr(numeric_only=True)
print(correlation["Price_lakhs"].sort_values(ascending=False))

# Visualize area vs price
plt.figure(figsize=(8, 5))
plt.scatter(df["Area_sqft"], df["Price_lakhs"])
plt.title("House Area vs House Price")
plt.xlabel("Area (Square Feet)")
plt.ylabel("Price (Lakhs)")
plt.grid(True)
plt.show()

# Visualize price distribution
plt.figure(figsize=(8, 5))
plt.hist(df["Price_lakhs"], bins=8)
plt.title("House Price Distribution")
plt.xlabel("Price (Lakhs)")
plt.ylabel("Number of Houses")
plt.show()
# Separate input features and target

X = df.drop("Price_lakhs", axis=1)

y = df["Price_lakhs"]

print("\n--- INPUT FEATURES (X) ---")
print(X.head())

print("\n--- TARGET PRICE (y) ---")
print(y.head())

print("\nFeatures and target separated successfully!")

from sklearn.model_selection import train_test_split

# Split dataset into training and testing data

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("\n--- DATA SPLITTING ---")
print("Training data:", X_train.shape)
print("Testing data:", X_test.shape)

print("\nData splitting completed successfully!")