# Israel Colman
# 11/18/2026

class product:

    def __init__(self, name, category, price, quantity):
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity

    def display_info(self):
        print(f'Product Name: {self.name}')
        print(f'Product Category: {self.category}')
        print(f'Product Price: {self.price}')
        print(f'Product Quantity: {self.quantity}')

    def inventory_value(self):
        self.stock_amount = self.price * self.quantity
        print(f'Total Stock Amount: {self.stock_amount}')

name1 = input('Enter Product Name: ')
category1 = input('Enter Category: ')
price1 = input('Enter Price: ')



