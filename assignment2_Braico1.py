# Parent Employee Class
class Employee:
    """ Generic class for all employees """
    def __init__(self, fname, lname, id, phone, start_yr):
        self._fname = fname
        self._lname = lname
        self._id = id
        self._phone = phone
        self._start_yr = start_yr

    def __str__(self):
        return f"{self._fname} {self._lname} (ID: {self._id})"


# Child classes
class GeneralManager(Employee):
    def __init__(self, fname, lname, id, phone, start_yr):
        super().__init__(fname, lname, id, phone, start_yr)

    def calculateCompensation(self, employees=None):
        total_revenue = 0
        if employees:
            for emp in employees:
                if isinstance(emp, ProjectManager):
                    total_revenue += emp.project_revenue()
                elif isinstance(emp, Programmer):
                    total_revenue += emp.project_revenue()
        return 0.03 * total_revenue

    def __str__(self):
        return f"General Manager: {super().__str__()}"


class ProjectManager(Employee):
    def __init__(self, fname, lname, id, phone, start_yr, proj_name, proj_revenue):
        super().__init__(fname, lname, id, phone, start_yr)
        self.proj_name = proj_name
        self.proj_revenue = proj_revenue

    def project_revenue(self):
        return self.proj_revenue

    def calculateCompensation(self, employees=None):
        return 0.05 * self.proj_revenue

    def __str__(self):
        return f"Project Manager: {super().__str__()} | Project: {self.proj_name}"


class Programmer(Employee):
    def __init__(self, fname, lname, id, phone, start_yr, proj, base_salary, proj_revenue):
        super().__init__(fname, lname, id, phone, start_yr)
        self.proj = proj
        self.base_salary = base_salary
        self.proj_revenue = proj_revenue

    def project_revenue(self):
        return self.proj_revenue

    def calculateCompensation(self, employees=None):
        return self.base_salary + 0.01 * self.proj_revenue

    def __str__(self):
        return f"Programmer: {super().__str__()} | Project: {self.proj}"


class Staff(Employee):
    def __init__(self, fname, lname, id, phone, start_yr, base_salary):
        super().__init__(fname, lname, id, phone, start_yr)
        self.base_salary = base_salary

    def years_served(self, current_year=2025):
        return current_year - self._start_yr

    def calculateCompensation(self, employees=None, current_year=2025):
        years = self.years_served(current_year)
        return self.base_salary + 100 * years

    def __str__(self):
        return f"Staff: {super().__str__()}"


# Function to create employees
def create_employee():
    entry_type = input("Enter employee type (general_manager, project_manager, programmer, staff): ").strip().lower()
    if entry_type == 'general_manager':
        fname = input("First Name: ")
        lname = input("Last Name: ")
        id = int(input("ID: "))
        phone = input("Phone: ")
        start_yr = int(input("Start Year: "))
        return GeneralManager(fname, lname, id, phone, start_yr)

    elif entry_type == 'project_manager':
        fname = input("First Name: ")
        lname = input("Last Name: ")
        id = int(input("ID: "))
        phone = input("Phone: ")
        start_yr = int(input("Start Year: "))
        proj_name = input("Project Name: ")
        proj_revenue = float(input("Project Revenue: "))
        return ProjectManager(fname, lname, id, phone, start_yr, proj_name, proj_revenue)

    elif entry_type == 'programmer':
        fname = input("First Name: ")
        lname = input("Last Name: ")
        id = int(input("ID: "))
        phone = input("Phone: ")
        start_yr = int(input("Start Year: "))
        proj_name = input("Project Name: ")
        salary = float(input("Base Salary: "))
        proj_revenue = float(input("Project Revenue: "))
        return Programmer(fname, lname, id, phone, start_yr, proj_name, salary, proj_revenue)

    elif entry_type == 'staff':
        fname = input("First Name: ")
        lname = input("Last Name: ")
        id = int(input("ID: "))
        phone = input("Phone: ")
        start_yr = int(input("Start Year: "))
        salary = float(input("Base Salary: "))
        return Staff(fname, lname, id, phone, start_yr, salary)

    else:
        print("Invalid employee type.")
        return None


# Function to print compensation for all employees
def comp():
    employees = []

    # Pre-populate with one of each employee type (requirement)
    employees.append(GeneralManager("Alice", "Smith", 1, "555-1000", 2010))
    employees.append(ProjectManager("Bob", "Jones", 2, "555-2000", 2015, "Apollo", 500000))
    employees.append(Programmer("Carol", "White", 3, "555-3000", 2018, "Apollo", 80000, 500000))
    employees.append(Staff("Dan", "Brown", 4, "555-4000", 2020, 40000))

    # Allow user to add more employees
    while True:
        employee = create_employee()
        if employee:
            employees.append(employee)
        prompt = input("Add another employee? (yes/no): ").strip().lower()
        if prompt != 'yes':
            break

    # Print compensation for all employees
    for emp in employees:
        comp_amount = emp.calculateCompensation(employees=employees)
        print(f"{emp}: ${comp_amount:,.2f}")


if __name__ == "__main__":
    comp()

"""
Reflection: Copilot's work here was greatly appreciated as I have always struggled with Object Oriented Programming throughout undergrad. 
The AI helped me understand how to structure classes, inheritance and polymorphism properly. 
It also suggested useful methods like calculateCompensation and project_revenue, which made the code easier to read.
I learned to implement dictionaries to manage project revenues effectively. Overall, the AI's help made the coding process 
smoother and more efficient.
"""