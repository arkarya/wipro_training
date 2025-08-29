import mysql.connector


class ProductDAO:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password = "Password@1",
            database="Wipro_Training"
        )
        self.cursor = self.conn.cursor()

    def display_products(self):
        select_from_table = "select * from Products"
        self.cursor.execute(select_from_table)
        products = self.cursor.fetchall()

        if len(products) == 0:
            return print("No products in list to perform this operation")
        else:
            return products

    def insert_products(self, data):
        insert_into_table = "insert into Products(Product_ID, Name, Category, Quantity, Price) values (%s, %s, %s)"
        self.cursor.execute(insert_into_table, data)
        self.conn.commit()
        return True

    def update_products(self, product_id, price):
        update_table = f"update products SET Price = %s where Product_ID = %s"
        self.cursor.execute(update_table, (price, product_id))
        self.conn.commit()
        return True

    def delete_products(self, product_id):
        delete_from_table = "delete from products where Product_ID = %s"
        self.cursor.execute(delete_from_table, (product_id,))
        self.conn.commit()
        return True

    def search_products(self, product_id):
        search_table = "select * from products where Product_ID = %s"
        self.cursor.execute(search_table, (product_id,))
        products = self.cursor.fetchall()
        if len(products) == 0:
            return print("No products found")
        else:
            return products
