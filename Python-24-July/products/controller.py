from product import Product
from service import Service

def main():
    service = Service()

    operation = int(input("Select the operation you want to perform: "))
    print("1. Show Products")
    print("2. Add Products")
    print("3. Update Products")
    print("4. Delete Products")
    print("5. Search Products")
    match operation:
        case "1":
            service.show_products()
        case "2":

            pid = int(input("Enter product ID: "))
            name = input("Enter product name: ")
            category = input("Enter product category: ")
            quantity = int(input("Enter product quantity: "))
            price = float(input("Enter product price: "))
            service.add_products()
        case "3":
            service.update_products()
        case "4":
            service.delete_products()




