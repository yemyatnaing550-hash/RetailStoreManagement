from product import Product


class Inventory:
    """Manage the products in the retail store."""

    def __init__(self):
        self.products = []

    def add_product(self, product):
        for existing_product in self.products:
            if existing_product.product_id == product.product_id:
                print("*** Product already exists! ***")
                return

        self.products.append(product)
        print("*** Product added successfully! ***")


    def display_products(self):
        # Display all products using a for loop.
        if self.products == []:
            print("*** No products available! ***")
        else:
            for product in self.products:
                product.display_product()
                print()

    def find_product(self, product_id):
        # Search for a product using its ID.
        for product in self.products:
            if product.product_id == product_id:
                return product

        return None

    def remove_product(self, product_id):
        # Remove a product using its ID.
        product = self.find_product(product_id)

        if product is None:
            print("*** Product not found! ***")
        else:
            self.products.remove(product)
            print("*** Product removed successfully! ***")

    def display_low_stock(self):
        low_stock_found = False
        for product in self.products:
            if product.quantity <= 10:
                product.display_product()
                low_stock_found = True

        if not low_stock_found:
            print("*** No low stock products found! ***")


