class Supplier:
    """Represent a supplier of the retail store."""

    def __init__(self, supplier_id, name, contact):
        # Store the supplier ID
        self.supplier_id = supplier_id
        # Store the supplier name
        self.name = name
        # Store the contact number
        self.contact = contact
        # Create an empty list for supplied products
        self.products = []

        
    def display_supplier(self):
        print("Supplier ID:", self.supplier_id)
        # Display the supplier name
        print("Supplier name:", self.name)
        # Display the contact number
        print("Supplier contact:", self.contact)
        # Display the supplied products
        print("Supplied products:", self.products)

    def update_contact(self, new_contact):
            if new_contact != "":
                self.contact = new_contact
                print("Your contact is successfully updated!")
            else:
                print("Invalid contact!")

    def add_supplied_product(self, product):
        # Check if the product already exists
            if product in self.products:
                print ("The product already exists!")
        # Add the product if it does not exist
        # Display a success or error message
            else:
                self.products.append(product)
                print("You have successfully added the product!")

    def remove_supplied_product(self, product):
        # Check if the product exists in the list
        # Remove the product if it exists
        # Display a success or error message
            if product in self.products:
                self.products.remove(product)
                print("You have successfully removed the product!")
            else:
                print("The product does not exist!")
       
        

