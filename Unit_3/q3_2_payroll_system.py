# Name: Abhay Kumar Sahu | ERP No: RU-25-10035 | Unit: 3 | Question: 3.2

class Employee:
    def __init__(self, eid, name, dept, base):
        self.eid = eid
        self.name = name
        self.dept = dept
        self.base = base

    def calculate_salary(self):
        return self.base

    def display_info(self):
        print(f"{self.eid} | {self.name} ({self.dept}) | Salary: {self.calculate_salary():.2f}")

class FullTimeEmployee(Employee):
    def __init__(self, eid, name, dept, base, hra, da, bonus):
        super().__init__(eid, name, dept, base)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return self.base + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, eid, name, dept, rate, hrs):
        super().__init__(eid, name, dept, 0)
        self.rate, self.hrs = rate, hrs

    def calculate_salary(self):
        return self.rate * self.hrs

class Intern(Employee):
    def __init__(self, eid, name, dept, stipend, att):
        super().__init__(eid, name, dept, stipend)
        self.att = att

    def calculate_salary(self):
        return self.base * self.att

staff = [
    FullTimeEmployee("E101", "Aarav", "CSE", 50000, 10000, 5000, 8000),
    PartTimeEmployee("E102", "Neha", "AI", 600, 40),
    Intern("E103", "Rohan", "IT", 15000, 0.9)
]

tot = 0
print("--- Monthly Payroll Report ---")
for e in staff:
    e.display_info()
    tot += e.calculate_salary()
print(f"Total Expenditure: {tot:.2f}")