from myproject.repositories.EmployeeRepository import EmployeeRepository


class EmployeeService:
    def __init__(self):
        self.repo =EmployeeRepository()


    def get_all_employees(self):
        return self.repo.get_all_employees()


    def get_employee(self, emp_id):
        return self.repo.get_employee_by_id(emp_id)


    def create_employee(self, data):
        if data['month_salary']<=0:
            return{"error:":"Salary must be greater than 0"}


        return self.repo.add_employee(data)


