# RETAIL BILLING SYSTEM

## Project Description
This is a simple Retail Billing System made using Python and MySQL. It manages products, shopping cart, invoices and sales records.

## Technologies Used
- Python
- MySQL
- MySQL Connector
- VS Code

## Features
1. Add Product
2. Display Products
3. Update Product
4. Delete Product
5. Add To Cart
6. View Cart
7. Generate Invoice
8. Show Invoice
9. Sales Report
10. Low Stock Report

## Database Tables
- **products:** Stores product details.
- **cart:** Stores cart items.
- **sales:** Stores invoice details.
- **sale_items:** Stores sold product details.

## Setup Instructions
1. Install Python and MySQL.
2. Install MySQL Connector:
   `pip install mysql-connector-python`
3. Create database `retail_billing_db`.
4. Create the required tables.
5. Set your MySQL password in the Python code.

## How to Run
1. Open the project in VS Code.
2. Start MySQL Server.
3. Run the Python file.
4. Select an option from the menu.

## Input Rules
- Product ID must be an integer.
- Price must be numeric.
- Stock and quantity must be integers.
- Quantity must be greater than zero.
- Enter customer name while generating an invoice.

## Discount Rules
- Above Rs. 1000: 10% discount.
- Rs. 1000 or below: 5% discount.

## Test Cases
The project was tested by adding, displaying, updating and deleting products. Cart operations, invoice generation, saved invoice display, sales report and low stock report were also tested.

## Known Limitations
- Terminal-based application.
- Requires MySQL Server.
- CSV export is not included.
- Discount rates are fixed.

## Conclusion
This project helped me learn Python, MySQL, CRUD operations, database connectivity and invoice management.