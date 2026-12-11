import numpy as np 

marks = np.array([68, 73, 56, 85, 90])

print(marks)
print(type(marks))
print(f"Total: {np.sum(marks)}")
print(f"Average: {np.mean(marks)}")
print(f"Highest: {np.max(marks)}")
print(f"Lowest: {np.min(marks)}")
print(f"Sorted: {np.sort(marks)}")
print(marks + 5)
print(marks - 5)
print(marks * 2)
print(marks / 2)
print(marks[0])
print(marks[1])
print(marks[1:4])
print(marks[marks > 80])

marks = np.array([
  [78, 85, 92],
  [67, 88, 76],
  [90, 95, 89]
])

print(marks)
print(marks.shape)
print(marks[0])
print(marks[1,2])

marks1 = np.array([45, 67, 89, 92, 56, 78])

print("Average Marks: ", np.mean(marks1))
print("Maximum Marks: ", np.max(marks1))
print("Minimum Marks: ", np.min(marks1))

print(marks1 + 5)

print(marks1[marks1 > 70])

marks2 = np.array([
  [78, 85, 92],
  [67, 88, 76],
  [90, 95, 89]
])
print(marks2)
print("Shape:", marks2.shape)
print("Rows:", marks2.shape[0])
print("Columns:", marks2.shape[1])