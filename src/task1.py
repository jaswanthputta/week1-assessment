# =====================================================
# TASK 1: PYTHON CORE, OOP AND ERRORS
# =====================================================

# Employee dataset

employees = [
    {"id": 1, "name": "Arun", "department": "Sales",
     "salary": 30000, "city": "Chennai"},
    {"id": 2, "name": "Priya", "department": "HR",
     "salary": 45000, "city": "Chennai"},
    {"id": 3, "name": "Rahul", "department": "IT",
     "salary": 60000, "city": "Bangalore"},
    {"id": 4, "name": "Divya", "department": "IT",
     "salary": 75000, "city": "Chennai"},
    {"id": 5, "name": "Karthik", "department": "Finance",
     "salary": 90000, "city": "Mumbai"},
    {"id": 6, "name": "Meena", "department": "Sales",
     "salary": 52000, "city": "Bangalore"},
    {"id": 7, "name": "Suresh", "department": "IT",
     "salary": 68000, "city": "Chennai"},
    {"id": 8, "name": "Anitha", "department": "HR",
     "salary": 48000, "city": "Mumbai"}
]


# Question 1: Function using default arguments, *args and **kwargs

def bonus(salary, rate=0.1, *extras, **options):
    result = salary * rate + sum(extras)

    if "cap" in options:
        result = min(result, options["cap"])

    return result


print("Bonus:", bonus(50000, 0.1, 500, 300, cap=6000))


# Question 2: Create Employee class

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
        return f"Name: {self.name}, Salary: {self.salary}"


# Question 3: Manager class using inheritance and super()

class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return (
            f"Name: {self.name}, Salary: {self.salary}, "
            f"Team Size: {self.team_size}"
        )


employee1 = Employee("Arun", 30000)

print(employee1.get_details())
print("Annual Salary:", employee1.annual_salary())

manager1 = Manager("Rahul", 80000, 5)
print(manager1.get_details())


# Question 4: Custom exception using try, except and finally

try:
    employee2 = Employee("Test", -500)

except InvalidSalaryError as error:
    print("Error:", error)

finally:
    print("Transaction finished")


# Question 5: List comprehension
# Find employees whose salary is above 50000

high_salary_names = [
    emp["name"] for emp in employees
    if emp["salary"] > 50000
]

print("Above 50000:", high_salary_names)


# Question 6: Use map and lambda to increase salary by 10%

salaries = [emp["salary"] for emp in employees]

increased_salaries = list(
    map(lambda salary: salary * 1.10, salaries)
)

print("10% increased salaries:", increased_salaries)


# Question 7: Use filter to find Chennai employees

chennai_employees = list(
    filter(lambda emp: emp["city"] == "Chennai", employees)
)

chennai_names = [emp["name"] for emp in chennai_employees]

print("Chennai:", chennai_names)


# Question 8: Loop using continue and break

for emp in employees:
    salary = emp["salary"]

    if salary == 0:
        continue

    if salary > 85000:
        print("First salary above 85000:", emp["name"], salary)
        break

    print(emp["name"], salary)
