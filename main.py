import csv

def bonus(salary, rate=0.1, *extras, **options):
    result = salary * rate + sum(extras)
    if "cap" in options:
        result = min(result, options["cap"])
    return result

print("Bonus:", bonus(50000, 0.1, 500, 1000, cap=60000))


class InvalidSalaryError(Exception):
    pass


class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12  

    def get_details(self):
        return f"Employee: {self.name}, Salary: {self.salary}"


class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return (
            f"Manager: {self.name}, "
            f"Salary: {self.salary}, "
            f"Team Size: {self.team_size}"
        )


manager = Manager("Arun", 50000, 5)
print(manager.get_details())
print("Annual Salary:", manager.annual_salary())

try:
    emp = Employee("Test", -500)
except InvalidSalaryError as e:
    print("Error:", e)
finally:
    print("Salary validation completed.")


try:
    with open("employees.csv", "r") as file:
        reader = csv.DictReader(file)
        employees = []
        for row in reader:
            row["salary"] = int(row["salary"])
            employees.append(row)

    above_50000 = [
        emp["name"] for emp in employees if emp["salary"] > 50000
    ]
    print("Above 50000:", above_50000)

    raised_salaries = list(
        map(lambda emp: emp["salary"] * 1.10, employees)
    )
    print("10% Raise:", raised_salaries)

    
    chennai_employees = list(
        map(
            lambda emp: emp["name"],
            filter(lambda emp: emp["city"].strip().lower() == "chennai", employees)
        )
    )
    print("Chennai:", chennai_employees)

except FileNotFoundError:
    print("Error: 'employees.csv' file not found. Please ensure the file exists.")

print("For Loop:")
salaries = [30000, 0, 45000, 60000, 90000, 52000]
for salary in salaries:
    if salary == 0:
        continue
    if salary > 85000:
        print("Stopped at:", salary)
        break 
    print("Processed salary:", salary)
