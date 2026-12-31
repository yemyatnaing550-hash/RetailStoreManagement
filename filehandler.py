from product import Product
from supplier import Supplier
from sale import Sale
def save_products(inventory):
    # Open the product file in write mode
    with open("products.txt", "w") as file:
        # Loop through all products in the inventory
        for product in inventory.products:

            # Write product information into the file
            line = f"{product.product_id},{product.name},{product.price},{product.quantity}\n"
            file.write(line)


def load_products(inventory):
    # Open the product file in read mode
    try:
        with open("products.txt", "r") as file:
            lines = file.readlines()

            # Loop through each line in the file
            for line in lines:
                # Separate the product information
                data = line.strip().split(",")
                # Check that the product record contains four values
                if len(data) != 4:
                    raise ValueError("Invalid product record!")

                # Retrieve the product information
                product_id = data[0]
                name = data[1]
                price = float(data[2])
                quantity = int(data[3])

                # Create a product object from the saved data
                new_product = Product(product_id, name, price, quantity)

                # Add the product to the inventory
                inventory.add_product(new_product)

    except FileNotFoundError:
        print("No saved product data found!")

    except (ValueError, IndexError):
        print("*** Invalid product data in file! ***")
        raise

    except OSError:
        print("*** Unable to read product file! ***")
        raise

def save_suppliers(suppliers):
    # Open the supplier file in write mode
    with open("suppliers.txt", "w") as file:
        # Loop through all suppliers
        for supplier in suppliers:

            # Convert supplied products into a single string
            supplied_products = "|".join(supplier.products)

            # Write supplier information into the file
            line = f"{supplier.supplier_id},{supplier.name},{supplier.contact},{supplied_products}\n"
            file.write(line)

def load_suppliers(suppliers):
    # Open the supplier file in read mode
    try:
        with open("suppliers.txt", "r") as file:
            lines = file.readlines()

            # Loop through each line in the file
            for line in lines:
                # Separate the supplier information
                data = line.strip().split(",")

                # Check that the supplier record contains four values
                if len(data) != 4:
                    raise ValueError("Invalid supplier record!")

                # Retrieve the supplier information
                supplier_id = data[0]
                name = data[1]
                contact = data[2]
                # Create a supplier object from the saved data
                new_supplier = Supplier(supplier_id, name, contact)

                # Restore the supplied product list
                if data[3] != "":
                    new_supplier.products = data[3].split("|")
                # Add the supplier to the suppliers list
                suppliers.append(new_supplier)

    except FileNotFoundError:
        print("No saved supplier data found!")

    except (ValueError, IndexError):
        print("*** Invalid supplier data in file! ***")
        raise

    except OSError:
        print("*** Unable to read supplier file! ***")
        raise

def save_sales(sales):
    # Open the sales file in write mode
    with open("sales.txt", "w") as file:
        # Loop through all sales
        for sale in sales:

            # Write sale information into the file
            line = f"{sale.sale_id},{sale.product.product_id},{sale.quantity},{sale.unit_price},{sale.processed}\n"
            file.write(line)

def load_sales(inventory, sales):
    # Open the sales file in read mode
    try:
        with open("sales.txt", "r") as file:
            lines = file.readlines()

            # Loop through each line in the file
            for line in lines:
                # Separate the sale information
                data = line.strip().split(",") 

                # Check that the sale record contains five values
                if len(data) != 5:
                    raise ValueError("Invalid sale record!")

                # Retrieve the sale information
                sale_id = data[0]
                product_id = data[1]
                quantity = int(data[2])
                unit_price = float(data[3])

                # Check that the saved sale status is valid
                if data[4] != "True" and data[4] != "False":
                    raise ValueError("Invalid sale status!")

                # Convert the saved status into a Boolean
                if data[4] == "True":
                    processed = True
                else:
                    processed = False

                # Find the product associated with the sale
                found_product = inventory.find_product(product_id)

                if found_product is None:
                    raise ValueError("Product associated with sale not found!")
                # Create a sale object from the saved data
                new_sale = Sale(sale_id, found_product, quantity)

                # Restore the original unit price and sale status
                new_sale.unit_price = unit_price
                new_sale.processed = processed

                # Add the sale to the sales list
                sales.append(new_sale)
    except FileNotFoundError:
        print("No saved sale data found!")

    except (ValueError, IndexError):
        print("*** Invalid sale data in file! ***")
        raise

    except OSError:
        print("*** Unable to read sale file! ***")
        raise

