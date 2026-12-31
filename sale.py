from product import Product


class Sale:
    """Represent a sale in the retail store."""

    def __init__(self, sale_id, product, quantity):
        # Store the sale ID
        self.sale_id = sale_id
        # Store the product object
        self.product = product
        # Store the quantity sold
        self.quantity = quantity
         # Track whether the sale has been processed
        self.processed = False
        # Store the original unit price
        self.unit_price = product.price

    def calculate_total(self):
        # Calculate the total price of the sale
        total = self.unit_price * self.quantity
        return total

    def display_sale(self):
        print("Sale ID:", self.sale_id)
        # Display the product name
        print("Product Name:" , self.product.name)
        # Display the unit price
        print("Unit Price:", self.unit_price)
        # Display the quantity purchased
        print ("Quantity:" , self.quantity)
        # Display the total price
        print("Total Price:" , self.calculate_total())
        # Display the sale status
        if self.processed:
            print("Status: Processed")
        else:
            print("Status: Not processed or cancelled")


    def process_sale(self):
        # Check if the sale has already been processed
        if self.processed == True:
            print("Sale has been already processed!")
        # Check if the purchased quantity is valid
        elif self.quantity <= 0:
            print("Invalid quantity!")

        # Check if enough stock is available
        elif self.quantity > self.product.quantity:
            print("Not enough stock!")
        # Remove stock and update the sale status
        else:
            self.unit_price = self.product.price
            self.product.remove_stock(self.quantity)
            self.processed = True
            print("Sale processed successfully!")

    def cancel_sale(self):
        # Check if the sale has been processed
        if  self.processed == True:

         # Restore the product stock
            self.product.add_stock(self.quantity)

        # Reset the processed status
            self.processed = False

        # Display a success message
            print("Sale cancelled successfully!")
            
        else:
            print("No processed sale to cancel!")
        

