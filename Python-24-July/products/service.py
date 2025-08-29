from dao import DAO
class Service:
    def __init__(self):
        self.dao = DAO()

    def show_products(self):
        return self.dao.show_products()

    def add_products(self, data):
        try:
            return self.dao.add_products(data)
        except Exception as e:
            return e
    def update_products(self, product_id, price):
        self.dao.update_products(product_id, price)

    def delete_products(self, product_id):
        self.dao.delete_products(product_id)

    def search_products(self, product_id):
        self.dao.search_products(product_id)
