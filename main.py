import json

def load_students():
    global students
    try:
      with open("students.json", "r") as file:
        students = json.load(file)
    except FileNotFoundError:
      students = []

def save_students():
  with open("students.json", "w") as file:
    json.dump(students, file, indent=4)
  print("Student records saved!")

def add_student():
  name = input("Enter student name: ")
  marks = []
  for i in range(3):
    mark = float(input(f"Enter marks for subject{i+1}: "))
    marks.append(mark)

  student = {"name": name, "marks": marks}
  students.append(student)
  print("Student added successfully!!")

def calculate_avg(marks):
  average = sum(marks) / len(marks)
  return average

def view_students():
  for student in students:
    print("Name: ", student['name'])
    print("Marks: ", student['marks'])
    average = calculate_avg(student['marks'])
    print("Average: ", average)
    print("\n")

def find_topper():
  topper = student[0]
  for student in students:
    if calculate_avg(student['marks']) > calculate_avg(topper['marks']):
      topper = student

  print("Topper: ", topper['name'])
  print("Average: ", calculate_avg(topper['marks']))

load_students()

while True:
  print("\nSTUDENT MANAGEMENT SYSTEM")
  print("1. Add Student")
  print("2. View Students")
  print("3. Find Topper")
  print("4. Exit")

  choice = input("Enter your choice: ")

  if choice == "1":
    add_student()
    save_students()

  elif choice == "2":
    view_students()

  elif choice == "3":
    if students: 
      find_topper()
    else:
      print("No student records found.")

  elif choice == "4":
    print("Thank you!")
    break

  else:
    print("Invalid choice!")