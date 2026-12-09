import json

students = [
    {"id": 101, "name": "Aarav Sharma", "grade": "A", "age": 20},
    {"id": 102, "name": "Priya Patel", "grade": "B+", "age": 21},
    {"id": 103, "name": "Rohan Verma", "grade": "A-", "age": 19},
    {"id": 104, "name": "Ananya Iyer", "grade": "A+", "age": 20},
    {"id": 105, "name": "Vikram Singh", "grade": "B", "age": 22}
]

with open("students.json", "w") as file:
  json.dump(students, file, indent = 4)

with open("students.json", "r") as file:
  loaded_students = json.load(file)

for student in loaded_students:
  print(f"ID: {student['id']} | Name: {student['name']} | Grade: {student['grade']} | Age: {student['age']}")