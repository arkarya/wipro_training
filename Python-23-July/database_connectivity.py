import mysql.connector

# connecting to the database
def create_connection():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        passwd="Password@1",
        database="Wipro_Training"
    )
    return conn

# creating the cursor
def create_cursor(conn):
    cursor = conn.cursor()
    return cursor




if __name__ == "__main__":
    try:
        conn = create_connection()
        cursor = create_cursor(conn)

        # creating a table
        #create_table = "create table if not exists Employees(Employee_id int, Name varchar(30), Department varchar(30))";
        #cursor.execute(create_table) # executes the sql command

        #Inserting values into the table
        """insert_into_table = "insert into Employees(Employee_id, Name, Department) values (%s, %s, %s)"
        Employee_id = int(input("Enter Employee ID: "))
        Name = input("Enter Employee Name: ")
        Department = input("Enter Employee Department: ")

        values = [(Employee_id, Name, Department)]
        cursor.executemany(insert_into_table, values)"""

        """update_into_table = "update Employees set Department = %s where Employee_id = %s"
        Department = input("Enter Department: ")
        Employee_id = int(input("Enter Employee ID: "))
        cursor.execute(update_into_table, (Department, Employee_id))"""

        """Employee_id = int(input("Enter Employee ID: "))

        field = ("Name", "Department")
        for i, f in enumerate(field):
            print(i, f)

        update_index = int(input("Enter the field you want to update: ")) #index to update Department
        #field_key = list(fields.keys())[update_index] #assign department to field key
        value = input(f"Enter the value of the {fields[update_index]}: ") #get the value of dept
        #fields.update({field_key : value})
        #fields[field_key] = value

        update_table = f"update Employees SET {fields[update_index]} = %s where Employee_id = %s" # dept repalcement success
        cursor.execute(update_table, (value , Employee_id))"""

        cursor.execute("select * from Products")
        products = cursor.fetchall()
        if len(products) == 0:
            print("No products found")
        else:
            print("Products found")


        conn.commit() # commit the changes into the database

        print("Data Inserted Successfully")

        cursor.close() # Close the cursor
        conn.close() # Close the connection

    except mysql.connector.Error as err:
        print(err)