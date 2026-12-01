import csv
import json

# 1. Writing and reading a text file
names = ["Arun", "priya", "Rahul", "Divya", "Karthik"]

with open("names.txt", "w") as file:
    for name in names:
        file.write(name + "\n")

print("Reading names.txt")
with open("names.txt", "r") as file:
    for line_number, name in enumerate(file, start=1):
        print(f"{line_number}.{name.strip()}")

# 2. Writing and reading a CSV file
students = [
    {"name": "Arun", "Marks": 55},
    {"name": "priya", "Marks": 60},
    {"name": "rahul", "Marks": 72},
    {"name": "divya", "Marks": 88},
    {"name": "karthik", "Marks": 45},
]

with open("students.csv", "w", newline="") as file:
    fieldnames = ["name", "Marks"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(students)

print("\nStudents with marks above 60:")
with open("students.csv", "r") as file:
    reader = csv.DictReader(file)
    for student in reader:
        if int(student["Marks"]) > 60:
            print(f"above 60: {student['name']} {student['Marks']}")

# 3. Writing and reading a JSON file
with open("students.json", "w") as file:
    json.dump(students, file, indent=2)

print("\nReading students.json:")
with open("students.json", "r") as file:
    data = json.load(file)
    for student in data:
        print(student["name"], student["Marks"])

# 4. Handling a missing file
print("\nchecking missing file:")
try:
    with open("missing.txt", "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("missing.txt -> file not found")
