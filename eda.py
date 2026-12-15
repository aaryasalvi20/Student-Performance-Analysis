import pandas as pd
import numpy as np

data = {
  "Name": ["Aarav", "Riya", "Kabir", "Ananya", "Meera", "Dev", "Ishita", "Rahul", "Sneha", "Arjun"],
  "Gender": ["Male", "Female", "Male", "Female", "Female", "Male", "Female", "Male", "Female", "Male"],
  "Maths": [85, 92, 76, 89, 95, 65, 88, 72, 98, 80],
  "Science": [78, 88, 82, 91, 93, 70, 85, 75, 96, 84],
  "English": [90, 85, 79, 87, 96, 68, 91, 74, 89, 82],
  "Study_Hours": [3, 5, 2, 4, 6, 1, 4, 2, 7, 3]
}

df = pd.DataFrame(data)
print(df, "\n")
print(df["Maths"].mean(), "\n")
print(df["Maths"].median(), "\n")
print(df["Maths"].mode(), "\n")
print(df["Maths"].std(), "\n")
print(df.describe(), "\n")
print(df[["Maths", "Science", "English"]].mean(), "\n")
print(df[["Maths", "Science", "English"]].max(), "\n")
print(df[["Maths", "Science", "English"]].min(), "\n")
print(df.groupby("Gender")["Maths"].mean(), "\n")
print(df.groupby("Gender")[["Maths", "Science", "English"]].mean(), "\n")
print(df.groupby("Gender")["Maths"].max(), "\n")
print(df.groupby("Gender")["Maths"].min(), "\n")
print(df.groupby("Gender")["Maths"].count(), "\n")
print(df.sort_values(by="Maths", ascending=False), "\n")
print(df.sort_values(by="Maths", ascending=False).head(3), "\n")
print(df.sort_values(by=["Science", "English"], ascending=[False, False]), "\n")
print(df[["Study_Hours", "Maths", "Science", "English"]].corr(), "\n")

df["Total"] = df["Maths"] + df["Science"] + df["English"]
df["Average"] = df["Total"] / 3
print(df[["Name", "Gender", "Total", "Average"]], "\n")
print(df[df["Average"] == df["Average"].max()][["Name", "Average"]], "\n")

topper = df.loc[df["Total"].idxmax()]
print("Topper:", topper["Name"])
print("Total marks:", topper["Total"], "\n")

marks = pd.Series([70, 75, 78, 80, 82, 85, 88, 95, 200])

Q1 = marks.quantile(0.25)
Q3 = marks.quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = marks[(marks < lower) | (marks > upper)]

print("Lower boundary:", lower)
print("Upper boundary:", upper)
print("Outliers:", outliers)