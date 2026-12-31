# Chris Retail Store Management System

## Project Overview

The Chris Retail Store Management System is a program developed using Python to help small retail stores manage their daily operations. It allows users to manage products, inventory, suppliers and sales through a menu-based interface. All product, supplier and sales records are saved in text files and loaded when the program starts.

## Main Features

- Product Management: Add, display, search, update prices and remove products.
- Inventory Management: Add and remove stock, display current stock and identify low-stock products.
- Supplier Management: Add suppliers, update contact details and manage supplied products.
- Sales Management: Process, display, search and cancel sales.
- Revenue Calculation: Calculate total revenue from processed sales.
- File Handling: Save and load product, supplier and sales records.
- Input Validation: Handle invalid inputs and prevent duplicate IDs.

## Project Structure

- main.py - Controls the main menu and user interaction.
- product.py - Contains the Product class and product operations.
- inventory.py - Contains the Inventory class and manages stock.
- supplier.py - Contains the Supplier class and supplier operations.
- sale.py - Contains the Sale class and handles sales transactions.
- filehandler.py - Handles saving and loading data.

## Requirements

- Python 3
- A terminal or an IDE such as Visual Studio Code


## How to Run the Program

1. Download or clone the project from GitHub.
2. Open the RetailStoreManagement folder in Visual Studio Code.
3. Open a terminal in the project folder.
4. Run the program using python3 main.py.
5. Choose an option from the main menu.
6. Select option 5 from the main menu to save all data and exit.

## Example Usage

- Select option 4 (Manage Sales).
- Select option 1 (Process New Sale).
- Enter a unique sale ID.
- Enter product ID P001.
- Enter quantity 5.
- At a unit price of 3.00, the sale totals 15.00.
- The stock quantity automatically decreases by 5 units.

## Data Storage

- products.txt - Stores product details, prices and stock quantities.
- suppliers.txt - Stores supplier details and supplied products.
- sales.txt - Stores sales records, unit prices, quantities and sale status.

## Author

- Name: Ye Myat Naing
- Programme: BSc Computer Science
- University: GISMA University of Applied Sciences