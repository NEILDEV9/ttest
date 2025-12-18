

class Employee:

    def __init__(self, emp_id, name, position , monthly_salary ):
        self.emp_id = emp_id
        self.name = name
        self.position = position
        self.monthly_salary = monthly_salary




    def to_dict(self):
       return{
           'emp_id':self.emp_id,
           'name': self.name ,
           'monthly_salary': self.monthly_salary,
           'position': self.position
       }
