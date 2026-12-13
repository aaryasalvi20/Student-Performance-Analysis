import pandas as pd
import numpy as np

# data = {
#     "Name": ["Aarav", "Riya", "Kabir", "Ananya", "Meera", "Riya"],
#     "Age": [20, 19, np.nan, 20, 19, 19],
#     "Maths": [85, 92, 76, np.nan, 95, 92],
#     "Science": [78, 88, 82, 91, 93, 88],
#     "City": ["Mumbai", "Pune", "Mumbai", "Nashik", None, "Pune"]
# }

# df = pd.DataFrame(data)

# print("Original dataset:")
# print(df)

# print("\nMissing values:")
# print(df.isnull().sum())

# # Fill missing values
# df["Age"] = df["Age"].fillna(df["Age"].median())
# df["Maths"] = df["Maths"].fillna(df["Maths"].mean())
# df["City"] = df["City"].fillna(df["City"].mode()[0])

# # Remove duplicate rows
# df = df.drop_duplicates()

# print("\nCleaned dataset:")
# print(df)

# print("\nFinal missing values:")
# print(df.isnull().sum())

# print("\nFinal dataset shape:")
# print(df.shape)

data = {
    "Name": ["Aarav", "Riya", "Kabir", "Ananya", "Meera", "Riya", "Dev"],
    "Age": [20, 19, np.nan, 20, 19, 19, 21],
    "Marks": [85, 92, 76, np.nan, 95, 92, 81],
    "City": ["Mumbai", "Pune", "Mumbai", None, "Nashik", "Pune", "Mumbai"]
}

df = pd.DataFrame(data)

print("\nComplete dataset: ")
print(df)
print("\nNo. of missing values: ")
print(df.isnull().sum())

df["Age"] = df["Age"].fillna(df["Age"].median())
print("\nFilled missing values of Age: ")
print(df[["Name", "Age"]])

df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
print("\nFilled missing values of Marks: ")
print(df[["Name", "Marks"]])

df["City"] = df["City"].fillna(df["City"].mode()[0])
print("\nFilled missing values of City: ")
print(df[["Name", "City"]])

print("\nNo. of duplicate rows: ")
print(df.duplicated().sum())

df_duplicates = df.drop_duplicates()
print("\nRemoved duplicates: ")
print(df_duplicates)

print("\nFinal missing values: ")
print(df.isnull().sum())

print("\nShape of Dataset: ")
print(df.shape)