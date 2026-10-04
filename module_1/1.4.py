#OOP (Object-Oriented Programming)

class Product:
    def __init__(this, name, price):
            this.name = name
            this.price = price
    
    def get_details(this):
        return f"Product name: {this.name}, Product Price: {this.price}"

product1 = Product("Laptop", 85000)
print(product1.get_details())

