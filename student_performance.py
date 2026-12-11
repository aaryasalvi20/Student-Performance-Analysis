import pandas as pd

data = {
  "Name": ["Aarav", "Riya", "Kabir", "Ananya"],
  "Age": [20, 19, 21, 20], 
  "Marks": [85, 92, 76, 89]
}

df = pd.DataFrame(data)
print(df)
# print(df.head())
# print(df.tail())
# print(df.shape)
# print(df.columns)
# print(df.info())
# print(df.describe())
print(df["Name"])
print(df[["Name", "Marks"]])
print(df.iloc[0])
print(df.iloc[0:2])

print(df[df["Marks"] > 80])
print(df[df["Age"] == 20])
print(df[df["Marks"] > 80][["Name", "Marks"]])