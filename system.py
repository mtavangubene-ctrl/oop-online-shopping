class Product:
    def _init_(self, product_id, name, price, quantity):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.quantity = quantity
        

# Create one product object
phone = Product("P001", "Samsung Phone", 500000, 10)

# Display the product details
print("Product ID:",phone.product_id)
print("Product Name:",phone.name)
print("Price:",phone.price)
print("Quantity:",phone.quantity)


