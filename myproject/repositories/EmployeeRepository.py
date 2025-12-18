from myproject.models.employee import Employee


class EmployeeRepository:
    def __init__(self):
        self.employee= [
            Employee(1, 'John', 'Manager' , 8000000),
            Employee(2, 'neil', 'AM', 80000000)
        ]

    def get_all_employees(self):
        return [emp.to_dict() for emp in self.employee]


    def get_employee_by_id(self , emp_id):
        employee = next((emp for emp in self.employee if emp.emp_id == emp_id), None)
        return employee.to_dict() if employee else None

    def add_employee(self , data):
        new_id = len(self.employee)+1
        new_employee = Employee(new_id , data['name'], data['position'], data['monthly_salary'])
        self.employee.append(new_employee)
        return new_employee.to_dict()

    







