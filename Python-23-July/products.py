import mysql.connector

def create_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        passwd="Password@1",
        database="Wipro_Training"
    )
    return connection


def create_cursor(connection):
    cursor_conn = connection.cursor()
    return cursor_conn

class ProductIDError(Exception):
    def __init__(self):
        super().__init__("Product ID")



def display_products(cursor_conn):
        select_from_table = "select * from Products"
        cursor_conn.execute(select_from_table)
        products = cursor.fetchall()

        if len(products) == 0:
            return print("No products in list to perform this operation")
        else:
            return products

def insert_products(connection, cursor_conn):
    insert_into_table = "insert into Products(Product_ID, Name, Category, Quantity, Price) values (%s, %s, %s)"

    total_records = int(input("Enter Total Number of Records to insert: "))
    records = []

    for i in range(1, total_records + 1):
        product_id = input("Enter Product ID: ")
        name = input("Enter Product Name: ")
        category = input("Enter Product Category: ")
        quantity = input("Enter Product Quantity: ")
        price = input("Enter Product Price: ")
        data = (product_id, name, category, quantity, price)
        records.append(data)

    cursor_conn.executemany(insert_into_table, records)
    connection.commit()
    print("Product inserted successfully")

def update_products(connection, cursor_conn):
    product_id = input("Enter the product id of the product to update: ")

    fields = ("Name", "Category", "Quantity" , "Price")
    for index, field in enumerate(fields):
        print(index, field)

    update_index = int(input("Enter the field you want to update: "))
    value = input(f"Enter the value of the {fields[update_index]}: ")

    update_table = f"update products SET {fields[update_index]} = %s where Product_ID = %s"
    cursor_conn.execute(update_table,(value, product_id))
    connection.commit()

    print(product_id ," updated successfully")

def delete_products(connection, cursor_conn):
    delete_from_table = "delete from products where Product_ID = %s"
    product_id = input("Enter Product ID: ")

    cursor_conn.execute(delete_from_table, (product_id,))
    connection.commit()

    print(product_id," deleted successfully")


def search_products(cursor_conn):
    product_id = input("Enter the product ID: ")
    search_table = "select * from products where Product_ID = %s"
    cursor_conn.execute(search_table, (product_id,))
    products = cursor.fetchall()

    if products is None:
        return print("No products found.")
    else:
        return products

def exit_program(connection, cursor_conn):
    cursor_conn.close()
    connection.close()
    exit(0)

if __name__ == "__main__":
    try:
        conn = create_connection()
        cursor = create_cursor(conn)

        while True:
            print("1. Display Products")
            print("2. Insert Products")
            print("3. Update Products")
            print("4. Delete Products")
            print("5. Search Products")
            print("6. Exit")

            choice = input("Enter the operation you want to perform: ")
            match choice:
                case "1":
                    display_products(cursor)
                case "2":
                    insert_products(conn, cursor)
                case "3":
                    update_products(conn, cursor)
                case "4":
                    delete_products(conn, cursor)
                case "5":
                    search_products(cursor)
                case "6":
                    exit()

    except mysql.connector.Error as err:
        print(err)