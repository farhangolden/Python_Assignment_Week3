# RETAIL BILLING SYSTEM

## 1. Introduction
Retail Billing System is a simple Python project used to manage products,stock,shopping cart and sales. It uses MySQL to store product and billing data.

## 2. Technologies Used
- Python
- MySQL
- MySQL Connector
- CSV Module

## 3. Features
- Add new products
- Display all products
- Update product details
- Delete products
- Add products to cart
- View cart
- Generate invoice
- Show saved invoices
- Sales report
- Export sales report to CSV
- Export products to CSV
- Low stock report

## 4. Database
Database Name:`retail_billing_db`

Tables:
- products
- cart
- sales
- sale_items

## 5. How to Run

1. Install Python.
2. Install MySQL.
3. Install MySQL Connector using:
   `pip install mysql-connector-python`
4. Create the database `retail_billing_db` in MySQL.
5. Open the project in VS Code.
6. Run the Python file:
   `python main.py`

## 6. Input Rules
- Product ID must be unique.
- Price must be a valid number.
- Stock and quantity should be positive.
- Product must be available before adding it to cart.
- Enter a valid menu option.

## 7. Discount Rules
- If subtotal is above ₹1000, discount is 10%.
- Otherwise,discount is 5%.

## 8. Test Cases
- Add a new product.
- Display all products.
- Update product price.
- Delete a product.
- Add products to cart.
- Check insufficient stock.
- Generate an invoice.
- View sales report.
- Export products and sales data to CSV.
- Check low stock products.

## 9. Known Limitations
- The system works on a local computer.
- MySQL must be running.
- It is a basic command-line application.
- It does not have a graphical user interface.

## 10. Conclusion
This project helps to manage products,stock and sales easily.It also generates invoices and exports data into CSV files.