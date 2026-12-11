import pandas as pd

data = {
    "Name": ["Aarav", "Riya", "Kabir", "Ananya", "Meera"],
    "Age": [20, 19, 21, 20, 19],
    "Maths": [85, 92, 76, 89, 95],
    "Science": [78, 88, 82, 91, 93],
    "English": [90, 85, 79, 87, 96]
}

# 1. Display the complete DataFrame.
df = pd.DataFrame(data)
print(df, "\n")

# 2. Display the first three rows.
print(df.iloc[0:3], "\n")

# 3. Find the number of rows and columns.
print(df.shape, "\n")

# 4. Display only Name and Maths.
print(df[["Name", "Maths"]], "\n")

# 5. Display students scoring above 85 in Maths.
print(df[df["Maths"] > 85][["Name", "Maths"]], "\n")

# 6. Calculate the average Maths marks.
print(df["Maths"].mean(), "\n")

# 7. Display statistical information using describe().
print(df.describe(), "\n")

# 8. Find the average Science marks.
print(df["Science"].mean(), "\n")

# 9. Find the student with the highest Maths marks.
print(df["Maths"].max(), "\n")

# 10. Display students whose Maths marks are above 80 AND Science marks are above 85.
print(df[(df["Maths"] > 80) & (df["Science"] > 85)][["Name", "Maths", "Science"]])