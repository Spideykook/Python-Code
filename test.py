'''Q1. Employee Work Analysis System
A company maintains daily work logs of its employees. You are asked to create a console-
based Python application to analyze this data.
Requirements:
1. Accept employee details from the user:
• Employee Name
• Department
• Hours Worked
2. Store multiple employee records in a suitable in-memory structure.
3. Implement the following operations:
• Display the total hours worked by employees belonging to each department.
• Display the names of employees who worked more than a specified number
of hours.
• Display all distinct departments available in the records.
4. The application must:
• Run continuously until the user chooses to exit.
• Skip invalid records without terminating execution.
• Stop execution gracefully based on user input.
5. Input rules:
• Employee name should be valid text.
• Hours worked must be numeric.
• Any invalid input must be handled properly.
6. Structure the program using reusable functions.
• At least one function should accept a flexible number of inputs.
• At least one function should use default values.
7. Implement any three of the following features:
• Efficient data transformation logic
• Lazy data processing

• Custom error handling
• Automated function behavior modification
• Safe duplication of complex data
• Pattern-based input validation
• Compact single-line processing logic
8. Output should be formatted clearly and be user-friendly.'''

class Employee:
    def __init__(self, name, department, hours_worked):
        self.name=name
        self.department=department
        self.hours_worked=hours_worked
    def __str__(self):
        return f"{self.name} {self.department} {self.hours_worked}"
employees:list[str,Employee]=[]
def add_employee():
    try:
        name=input("Enter name: ")
        if not name.isalpha():
            print("Invalid name! Only letters allowed.")
            return
        department=input("Enter department: ")
        hours=float(input("Enter hours worked: "))
        emp=Employee(name, department, hours)
        employees.append(emp)
        print("Employee added successfully!")
    except ValueError:
        print("Invalid input! Hours must be numeric.")
def hours_by_department():
    hours:dict[str, float]={}
    for emp in employees:
        hours[emp.department]=hours.get(emp.department, 0)+emp.hours_worked
    print("\nTotal Hours by Department:")
    for dept, hrs in hours.items():
        print(dept,hrs)
def employees_by_hours(n=6):
    print(f"\nEmployees who worked more than {n} hours:")
    found=False
    for emp in employees:
        if emp.hours_worked>n:
            print(emp.name)
            found=True
    if not found:
        print("No employees found.")
def distinct_departments():
    depts={emp.department for emp in employees}
    print("\nDepartments:")
    for d in depts:
        print(d)
def main():
    while True:
        print("\nEmployee Work Analysis System")
        print("1. Add Employee Record")
        print("2. Display Total Hours by Department")
        print("3. Display Employees Who Worked More Than Specified Hours")
        print("4. Display Distinct Departments")
        print("5. Exit")
        ch=input("Enter your choice: ")
        if ch=='1':
            add_employee()
        elif ch=='2':
            hours_by_department()
        elif ch=='3':
            try:
                n=float(input("Enter minimum hours: "))
                employees_by_hours(n)
            except ValueError:
                print("Invalid input!")
        elif ch=='4':
            distinct_departments()
        elif ch=='5':
            print("Bye!")
            break
        else:
            print("Please enter a correct option!")
if __name__ == "__main__":
    main()