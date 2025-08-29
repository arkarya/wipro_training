import mysql.connector

class DAO:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password = "Password@1",
            database = "wipro_training"
        )
        self.cursor = self.conn.cursor()

    def display_employees(self):
        select_all = "select * from employees"
        self.cursor.execute(select_all)
        employees_list = self.cursor.fetchall()
        return employees_list

    def add_employee(self,cleaned_data):
        insert = "insert into employees(eid, name, dept, salary) values (%s, %s, %s, %s)"
        self.cursor.executemany(insert, cleaned_data)
        self.conn.commit()
        return True

    def delete_employee(self, employee_id):
        delete = "delete from employees where employee_id = %s"
        self.cursor.execute(delete, (employee_id,))
        self.conn.commit()
        return True

    def update_employee(self, employee_id, cleaned_data):
        pass
    
    def search_employee(self, employee_id):
        search = "select * from employees where employee_id = %s"
        self.cursor.execute(search, (employee_id,))
        employee = self.cursor.fetchall()
        return employee