class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Book(Product):
    def __init__(self, name, price):
        super().__init__(name, price)


class Clothing(Product):
    def __init__(self, name, price):
        super().__init__(name, price)


class Electronics(Product):
    def __init__(self, name, price):
        super().__init__(name, price)


if __name__ == '__main__':
    pass