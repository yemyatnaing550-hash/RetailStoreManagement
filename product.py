class Product:
    """Represent a product in the retail store."""

    def __init__(self, product_id, name, price, quantity):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.quantity = quantity

    def display_product(self):
        print("Product ID:", self.product_id)
        print("Product name:", self.name)
        print("Price:", self.price)
        print("Stock quantity:", self.quantity)

    def update_price(self, new_price):
        if new_price > 0:
            self.price = new_price
            print("*** Price updated successfully! ***")
        else:
            print("*** Invalid price! ***")



    def add_stock(self, amount):
        # Check if the amount is positive.
        # Increase the stock quantity.
        if amount>0:
            self.quantity = self.quantity + amount
            print("*** Stock added successfully! ***")
        else:
            print("*** Invalid quantity! *** ")
        

    def remove_stock(self, amount):
        # Check if there is enough stock.
        # Decrease the stock quantity if valid.
        if amount <= 0:
            print("*** Invalid quantity! ***")
        elif amount > self.quantity:
            print("*** Not enough stock! ***")
        else:
            self.quantity = self.quantity - amount
            print("*** Stock removed successfully! ***")


