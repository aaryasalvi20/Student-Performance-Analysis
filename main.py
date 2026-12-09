students = [
  {"name": "Aarya", "marks1": 85, "marks2": 94, "marks3": 47},
  {"name": "Pearl", "marks1": 65, "marks2": 64, "marks3": 45},
  {"name": "Aryan", "marks1": 82, "marks2": 92, "marks3": 72},
  {"name": "Yug", "marks1": 45, "marks2": 30, "marks3": 35},
  {"name": "Dhruv", "marks1": 91, "marks2": 75, "marks3": 71}
]

max = 0
highest_average = None
for student in students:
  student["average"] = round((student["marks1"] + student["marks2"] + student["marks3"])/3, 2)
  if max < student["average"]:
    max = student["average"]
    highest_average = student
  print(student)

print("\nHighest Average student details: ", highest_average)