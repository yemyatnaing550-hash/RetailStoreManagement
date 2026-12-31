from product import Product
from inventory import Inventory
from supplier import Supplier
from sale import Sale

from filehandler import save_products, load_products
from filehandler import save_suppliers, load_suppliers
from filehandler import save_sales, load_sales

# Initialize the retail store management system
inventory = Inventory()
suppliers = []
sales = []

# Load the saved data when the program starts
try:
    load_products(inventory)
    load_suppliers(suppliers)
    load_sales(inventory, sales)

except (ValueError, IndexError, OSError):
    print("*** Unable to load saved data! ***")
    raise


def manage_products(inventory, sales):    
    # Display the product management menu
    # Ask the user to enter a choice
    # Perform the selected operation
    # Return to the main menu
    while True:
        print()
        print("=" * 40)
        print("          MANAGE PRODUCTS")
        print("=" * 40)
    
        print("1. Add Product")
        print("2. Display All Products")
        print("3. Search Products")
        print("4. Update Product Price")
        print("5. Remove Product")
        print("6. Back to Main Menu")

        print()
        product_choice = input("Enter your choice: ")
        if product_choice == "1":
            print("Adding a product...")

            product_id = input("Enter product ID: ").strip().upper()
            name = input("Enter product name: ").strip()

            # Validate product ID and name
            if product_id == "" or name == "":
                print("Product ID and name cannot be empty!")
                continue
            # Prevent commas from affecting the saved file format
            if "," in product_id or "," in name:
                print("*** Product ID and name cannot contain commas! ***")
                continue

            try:
                price = float(input("Enter product price:"))
                quantity = int(input("Enter product quantity:"))
            except ValueError:
                print("Invalid price or quantity!")
                continue

            # Validate the product price and quantity
            if price <= 0 or quantity < 0:
                print("Invalid price or stock quantity!")
                continue


            # Create a new product object
            new_product = Product(product_id, name, price, quantity)
            #Add the product to the inventory
            inventory.add_product(new_product)

        elif product_choice == "2":
            inventory.display_products()

        elif product_choice == "3":
            print("Searching for a product...")
            product_id = input("Enter product ID: ").strip().upper()

            found_product = inventory.find_product(product_id)
            if found_product is None:
                print("*** Product not found! ***")
            else:
                found_product.display_product()


        elif product_choice == "4":
            print("Updating product price...")

            product_id = input("Enter product ID: ").strip().upper()
            found_product = inventory.find_product(product_id)

            if found_product is None:
                print("*** Product not found! ***")
                continue

            try:
                new_price = float(input("Enter new price: "))
            except ValueError:
                print("*** Invalid price! ***")
                continue
            found_product.update_price(new_price)

            
        elif product_choice == "5":
            print ("Removing product...")

            product_id = input("Enter product ID: ").strip().upper()
            # Check whether the product has existing sales records
            sale_exists = False

            for sale in sales:
                if sale.product.product_id == product_id:
                    sale_exists = True
                    break

            # Prevent removing products with existing sales
            if sale_exists:
                print("*** Cannot remove product with existing sales! ***")
                continue
            inventory.remove_product(product_id)


        elif product_choice == "6":
            break

        else:
            print("Invalid choice. Please try again!")
        
def manage_inventory(inventory):
    # Display the inventory management menu
    while True:
        print()
        print("=" * 40)
        print("          MANAGE INVENTORY")
        print("=" * 40)

        print("1. Display Current Stock")
        print("2. Add Stock")
        print("3. Remove Stock")
        print("4. Display Low Stock Products")
        print("5. Back to Main Menu")

        print()
        inventory_choice = input("Enter your choice: ")



        if inventory_choice == "1":
            inventory.display_products()

        elif inventory_choice == "2":
            print("Adding stock...")
            product_id = input("Enter product ID: ").strip().upper()
            found_product = inventory.find_product(product_id)

            if found_product is None:
                print("*** Product not found! ***")
                continue

            try:
                amount = int(input("Enter quantity to add: "))
            except ValueError:
                print("*** Invalid quantity! ***")
                continue

            found_product.add_stock(amount)


        elif inventory_choice == "3":
            print("Removing stock...")

            product_id = input("Enter product ID: ").strip().upper()
            found_product = inventory.find_product(product_id)

            if found_product is None:
                print("*** Product not found! ***")
                continue

            try:
                amount = int(input("Enter quantity to remove: "))
            except ValueError:
                print("*** Invalid quantity! ***")
                continue

            found_product.remove_stock(amount)

    

        elif inventory_choice == "4":
            print("Displaying low stock products...")
            inventory.display_low_stock()

        elif inventory_choice == "5":
            break

        else:
            print("Invalid choice. Please try again!")

def find_supplier(suppliers, supplier_id):
    for supplier in suppliers:
        if supplier.supplier_id == supplier_id:
            return supplier

    return None
def manage_suppliers(suppliers):
    # Display the supplier management menu
    while True:
        print()
        print("=" * 40)
        print("           MANAGE SUPPLIERS")
        print("=" * 40)

        print("1. Add Supplier")
        print("2. Display All Suppliers")
        print("3. Search Supplier")
        print("4. Update Supplier Contact")
        print("5. Add Supplied Product")
        print("6. Remove Supplied Product")
        print("7. Back to Main Menu")

        print()
        supplier_choice = input("Enter your choice: ")

        if supplier_choice == "1":
            print("Adding a supplier...")

            supplier_id = input("Enter supplier ID: ").strip().upper()
            name = input("Enter supplier name: ").strip()
            contact = input("Enter supplier contact: ").strip()

            if supplier_id == "" or name == "" or contact == "":
                print("*** Supplier details cannot be empty! ***")
                continue
            # Prevent commas from affecting the saved file format
            if "," in supplier_id or "," in name or "," in contact:
                print("*** Supplier details cannot contain commas! ***")
                continue

            supplier_exists = False

            for supplier in suppliers:
                if supplier.supplier_id == supplier_id:
                    supplier_exists = True
                    break

            if supplier_exists:
                print("*** Supplier already exists! ***")
                continue
            # Create a new supplier object
            new_supplier = Supplier(supplier_id, name, contact)

            # Add the supplier to the list
            suppliers.append(new_supplier)

            print("*** Supplier added successfully! ***")


        elif supplier_choice == "2":
            print("Displaying all suppliers...")
            if len(suppliers) == 0:
                print("*** No suppliers available! ***")
            else:
                for supplier in suppliers:
                    supplier.display_supplier()
                    print()

        elif supplier_choice == "3":
            print("Searching for a supplier...")

            supplier_id = input("Enter supplier ID: ").strip().upper()
            found_supplier = find_supplier(suppliers, supplier_id)

            if found_supplier is None:
                print("*** Supplier not found! ***")
            else:
                found_supplier.display_supplier()


        elif supplier_choice == "4":
            print("Updating supplier contact...")

            supplier_id = input("Enter supplier ID: ").strip().upper()
            found_supplier = find_supplier(suppliers, supplier_id)

            if found_supplier is None:
                print("*** Supplier not found! ***")
                continue
            new_contact = input("Enter new contact: ").strip()
            # Validate the new supplier contact
            if "," in new_contact:
                print("*** Contact cannot contain commas! ***")
                continue
            found_supplier.update_contact(new_contact)



        elif supplier_choice == "5":
            print("Adding supplied product...")

            supplier_id = input("Enter supplier ID: ").strip().upper()
            found_supplier = find_supplier(suppliers, supplier_id)

            if found_supplier is None:
                print("*** Supplier not found! ***")
                continue
            product_name = input("Enter product name: ").strip().title()

            if product_name == "":
                print("*** Product name cannot be empty! ***")
                continue
            # Prevent invalid separators in supplied product names
            if "," in product_name or "|" in product_name:
                print("*** Product name cannot contain commas or | ! ***")
                continue
            found_supplier.add_supplied_product(product_name)


        elif supplier_choice == "6":
            print("Removing supplied product...")

            supplier_id = input("Enter supplier ID: ").strip().upper()
            found_supplier = find_supplier(suppliers, supplier_id)

            if found_supplier is None:
                print("*** Supplier not found! ***")
                continue
            product_name = input("Enter product name to remove: ").strip().title()

            if product_name == "":
                print("*** Product name cannot be empty! ***")
                continue

            found_supplier.remove_supplied_product(product_name)

        elif supplier_choice == "7":
            break

        else:
            print("Invalid choice. Please try again!")


def find_sale(sales, sale_id):
    for sale in sales:
        if sale.sale_id == sale_id:
            return sale

    return None


def manage_sales(inventory, sales):
    # Display the sales management menu
    while True:
        print()
        print("=" * 40)
        print("              MANAGE SALES")
        print("=" * 40)

        print("1. Process New Sale")
        print("2. Display All Sales")
        print("3. Search Sale")
        print("4. Cancel Sale")
        print("5. Display Total Revenue")
        print("6. Back to Main Menu")

        print()
        sale_choice = input("Enter your choice: ")

        if sale_choice == "1":
            print("Processing a new sale...")

            sale_id = input("Enter sale ID: ").strip().upper()

            if sale_id == "":
                print("*** Sale ID cannot be empty! ***")
                continue
            # Prevent commas from affecting the saved sale record
            if "," in sale_id:
                print("*** Sale ID cannot contain commas! ***")
                continue
            sale_exists = False

            for sale in sales:
                if sale.sale_id == sale_id:
                    sale_exists = True
                    break

            if sale_exists:
                print("*** Sale ID already exists! ***")
                continue
            product_id = input("Enter product ID: ").strip().upper()
            found_product = inventory.find_product(product_id)

            if found_product is None:
                print("*** Product not found! ***")
                continue
            try:
                quantity = int(input("Enter quantity to purchase: "))

            except ValueError:
                print("*** Invalid quantity! ***")
                continue

            # Create a new sale object
            new_sale = Sale(sale_id, found_product, quantity)

            # Process the sale
            new_sale.process_sale()

            # Store the sale if successfully processed
            if new_sale.processed:
                sales.append(new_sale)


        elif sale_choice == "2":
            print("Displaying all sales...")

            if len(sales) == 0:
                print("*** No sales available! ***")
            else:
                for sale in sales:
                    sale.display_sale()
                    print()


        elif sale_choice == "3":
            print("Searching for a sale...")

            sale_id = input("Enter sale ID: ").strip().upper()
            found_sale = find_sale(sales, sale_id)

            if found_sale is None:
                print("*** Sale not found! ***")
            else:
                found_sale.display_sale()


        elif sale_choice == "4":
            print("Cancelling a sale...")

            sale_id = input("Enter sale ID: ").strip().upper()
            found_sale = find_sale(sales, sale_id)
            if found_sale is None:
                print("*** Sale not found! ***")
                continue

            found_sale.cancel_sale()


        elif sale_choice == "5":
            print("Calculating total revenue...")

            total_revenue = 0

            for sale in sales:
                if sale.processed:
                    total_revenue += sale.calculate_total()
            print(f"Total Revenue: {total_revenue:.2f}")


        elif sale_choice == "6":
            break

        else:
            print("Invalid choice. Please try again!")


while True:

    print("=" * 45)
    print("      CHRIS RETAIL STORE MANAGEMENT SYSTEM")
    print("=" * 45)
    print()

    #Options choosing
    print("1. Manage Products")
    print("2. Manage Inventory")
    print("3. Manage Suppliers")
    print("4. Manage Sales")
    print("5. Exit")
    print()

    #input the choice
    #if valid-->output the choice
    #if not valid-->loop till the valid option
    choice = input("Enter your choice: ")

    while choice not in ["1", "2", "3", "4", "5"]:
        print("Invalid choice. Please try again!")
        choice = input("Enter your choice: ")

    if choice == "1":
        manage_products(inventory, sales)
    elif choice == "2":
        manage_inventory(inventory)
    elif choice == "3":
        manage_suppliers(suppliers)
    elif choice == "4":
        manage_sales(inventory, sales)
    elif choice == "5":
        # Save all data before exiting
        try:
            save_products(inventory)
            save_suppliers(suppliers)
            save_sales(sales)

            print("*** All data saved successfully! ***")

        except OSError:
            print("*** Unable to save data! Please try again. ***")
            continue

        print("Thank you for using the system!")
        break