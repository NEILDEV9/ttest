
from flask import Flask, jsonify, request

from myproject.services.EmployeeService import EmployeeService

app = Flask(__name__)
employee_service = EmployeeService()

@app.route('/employees', methods=['GET'])
def get_all_employees():
    employees = employee_service.get_all_employees()
    return jsonify(employees), 200

@app.route('/employee/<int:emp_id>', methods=['GET'])
def get_employee(emp_id):
    employee = employee_service.get_employee(emp_id)
    if employee:
        return jsonify(employee), 200
    return jsonify({'error': 'Employee not found'}), 404

@app.route('/employee', methods=['POST'])
def create_employee():
    data = request.get_json()
    if 'name' not in data or 'position' not in data or 'monthly_salary' not in data:
        return jsonify({'error': 'Missing required fields'}), 400
    if data['monthly_salary'] <= 0:
        return jsonify({'error': 'Salary must be greater than 0'}), 400
    new_employee = employee_service.create_employee(data)
    return jsonify(new_employee), 201

if __name__ == '__main__':
    app.run(debug=True)