import pandas as pd

# Load dataset
df = pd.read_csv("../data/raw/superstore.csv")

print("\n==============================")
print("DATASET SHAPE")
print("==============================")
print(df.shape)

print("\n==============================")
print("FIRST 5 ROWS")
print("==============================")
print(df.head(5))

print("\n==============================")
print("COLUMN DATA TYPES")
print("==============================")
print(df.dtypes)

print("\n==============================")
print("DATASET INFO")
print("==============================")
print(df.info())

print("\n==============================")
print("STATISTICAL SUMMARY")
print("==============================")
print(df.describe())

print("\n==============================")
print("MISSING VALUES PER COLUMN")
print("==============================")
print(df.isna().sum())

print("\n==============================")
print("DUPLICATE ROW COUNT")
print("==============================")
print(df.duplicated().sum())