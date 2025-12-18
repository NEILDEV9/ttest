# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.



from flask import Flask

from myproject.controllers import EmployeeController

app = Flask(__name__)

# Registering the controller with routes
app.register_blueprint(EmployeeController)

if __name__ == '__main__':
    app.run(debug=True)







