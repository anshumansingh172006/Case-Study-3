class Employee:
    def __init__(self, name, emp_id):
        self.name = name
        self.emp_id = emp_id

    def calculate_salary(self):
        return 0

    def display_details(self):
        print("Name:", self.name)
        print("ID:", self.emp_id)



class FullTimeEmployee(Employee):
    def __init__(self, name, emp_id, base_salary, bonus):
        super().__init__(name, emp_id)
        self.base_salary = base_salary
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, name, emp_id, rate, hours):
        super().__init__(name, emp_id)
        self.rate = rate
        self.hours = hours

    def calculate_salary(self):
        return self.rate * self.hours


class Intern(Employee):
    def __init__(self, name, emp_id, stipend):
        super().__init__(name, emp_id)
        self.stipend = stipend

    def calculate_salary(self):
        return self.stipend



e1 = FullTimeEmployee("Anshuman", 1, 50000, 5000)
e2 = PartTimeEmployee("Rahul", 2, 200, 50)
e3 = Intern("Vipul", 3, 10000)


employees = [e1, e2, e3]


for e in employees:
    e.display_details()
    print("Salary:", e.calculate_salary())
    print("------")
