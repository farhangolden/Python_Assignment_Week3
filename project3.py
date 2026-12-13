# RETAIL BILLING SYSTEM
# Assignment 2 - Week 2
import csv
import os
from datetime import datetime
import mysql.connector

# db=mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="bismillah"
# )
# cursor=db.cursor()
# cursor.execute("CREATE DATABASE IF NOT EXISTS retail_billing_db")
# print("Database Created Successfully!")
# db.close()

# =================================

# db=mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="bismillah",
#     database="retail_billing_db"
# )

# cursor=db.cursor()

# cursor.execute("""
# CREATE TABLE IF NOT EXISTS products (
#     product_id INT PRIMARY KEY,
#     name VARCHAR(100),
#     category VARCHAR(100),
#     price FLOAT,
#     stock INT,
#     reorder_level INT
# )
# """)
# print("Products Table Created Successfully!")

# # ================================================

# cursor.execute("""
# CREATE TABLE IF NOT EXISTS sales (
#     sale_id VARCHAR(50) PRIMARY KEY,
#     sale_date VARCHAR(50),
#     customer_name VARCHAR(100),
#     subtotal FLOAT,
#     discount FLOAT,
#     total FLOAT
# )
# """)
# print("Sales Table Created Successfully!")

# # =========================================

# cursor.execute("""
# CREATE TABLE IF NOT EXISTS sale_items (
#     item_id INT AUTO_INCREMENT PRIMARY KEY,
#     sale_id VARCHAR(50),
#     product_id INT,
#     quantity INT,
#     unit_price FLOAT,
#     line_total FLOAT,
#     FOREIGN KEY (sale_id) REFERENCES sales(sale_id),
#     FOREIGN KEY (product_id) REFERENCES products(product_id)
# )
# """)
# print("Sale Items Table Created Successfully!")
# print("All Tables Created Successfully!")
# db.close()

# cursor.execute("""
# CREATE TABLE IF NOT EXISTS cart (
#     product_id INT,
#     name VARCHAR(100),
#     price FLOAT,
#     quantity INT,
#     total FLOAT
# )
# """)

# print("Cart Table Created Successfully!")

class Product:

    def __init__(self,product_id,name,category,price,stock,reorder):
        self.product_id=product_id
        self.name=name
        self.category=category
        self.price=price
        self.stock=stock
        self.reorder =reorder

products=[]
cart=[]

def connect_db():

    db=mysql.connector.connect(
        host="localhost",
        user="root",
        password="bismillah",
        database="retail_billing_db")
    return db

def add_product():

    product_id=int(input("Enter Product ID: "))
    name=input("Enter Product Name: ")
    category=input("Enter Category: ")
    price=float(input("Enter Price: "))
    stock=int(input("Enter Stock: "))
    reorder=int(input("Enter Reorder Level: "))

    db=mysql.connector.connect(
        host="localhost",
        user="root",
        password="bismillah",
        database="retail_billing_db"
    )

    cursor=db.cursor()
    cursor.execute(
        "SELECT * FROM products WHERE product_id = %s",(product_id,))
    if cursor.fetchone():
        print("Product ID Already Exists!")
        db.close()
        return

    sql="INSERT INTO products VALUES (%s,%s,%s,%s,%s,%s)"
    values=(product_id,name,category,price,stock,reorder)
    cursor.execute(sql,values)

    db.commit()
    print("Product Saved Successfully!")
    db.close()


def display_products():

    db=mysql.connector.connect(
        host="localhost",
        user="root",
        password="bismillah",
        database="retail_billing_db"
    )

    cursor=db.cursor()
    cursor.execute("SELECT * FROM products")
    records=cursor.fetchall()

    print("\n--- PRODUCT LIST ---")
    for p in records:
        print("ID:",p[0])
        print("Name:",p[1])
        print("Category:",p[2])
        print("Price:",p[3])
        print("Stock:",p[4])
        print("--------------------")
    db.close()

def update_product():
    product_id=int(input("Enter Product ID: "))

    print("\n1.Update Name")
    print("2.Update Category")
    print("3.Update Price")
    print("4.Update Stock")
    print("5.Update Reorder Level")
    choice=input("What do you want to edit? (Choice)=")

    db=mysql.connector.connect(
        host="localhost",
        user="root",
        password="bismillah",
        database="retail_billing_db"
    )

    cursor=db.cursor()

    if choice=="1":
        value=input("Enter New Name: ")
        sql="UPDATE products SET name=%s WHERE product_id=%s"

    elif choice=="2":
        value=input("Enter New Category: ")
        sql="UPDATE products SET category=%s WHERE product_id=%s"

    elif choice=="3":
        value=float(input("Enter New Price: "))
        sql="UPDATE products SET price=%s WHERE product_id=%s"

    elif choice=="4":
        value=int(input("Enter New Stock: "))
        sql="UPDATE products SET stock=%s WHERE product_id=%s"

    elif choice=="5":
        value=int(input("Enter New Reorder Level: "))
        sql="UPDATE products SET reorder_level=%s WHERE product_id=%s"

    else:
        print("Invalid Choice!")
        db.close()
        return
    cursor.execute(sql,(value,product_id))
    db.commit()

    if cursor.rowcount>0:
        print("Product Updated Successfully!")
    else:
        print("Product Not Found!")
    db.close()


def delete_product():

    product_id=int(input("Enter Product ID: "))
    confirm=input("Are you sure you want to delete? (yes/no): ")

    if confirm.lower()=="yes":
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="bismillah",
            database="retail_billing_db"
            )

        cursor=db.cursor()
        cursor.execute("DELETE FROM products WHERE product_id=%s",(product_id,))
        db.commit()
        if cursor.rowcount>0:
            print("Product Deleted Successfully!")
        else:
            print("Product Not Found!")
        db.close()
    else:
        print("Delete Cancelled!")

def add_to_cart():

    display_products()

    product_id = int(input("Enter Product ID: "))
    quantity = int(input("Enter Quantity: "))

    db=connect_db()
    cursor=db.cursor()

    cursor.execute(
        "SELECT * FROM products WHERE product_id=%s",
        (product_id,))

    p=cursor.fetchone()
    if p:
        if quantity<=0 or quantity>p[4]:
            print("Insufficient Stock!")
        else:
            cursor.execute(
                "SELECT * FROM cart WHERE product_id=%s",
                (product_id,))

            old_item=cursor.fetchone()
            if old_item:
                new_quantity=old_item[3]+quantity
                new_total=p[3]*new_quantity

                cursor.execute(
                    "UPDATE cart SET quantity=%s, total=%s WHERE product_id=%s",(new_quantity,new_total,product_id))
            else:
                total=p[3]*quantity
                cursor.execute(
                    "INSERT INTO cart VALUES (%s,%s,%s,%s,%s)",(p[0],p[1],p[3],quantity,total))
            db.commit()
            print("Product Added To Cart!")
    else:
        print("Product Not Found!")
    db.close()

def display_cart():

    db=connect_db()
    cursor=db.cursor()

    cursor.execute("SELECT * FROM cart")
    items=cursor.fetchall()

    if not items:
        print("Cart Is Empty!")
    else:
        total_amount=0

        print("\n--- SHOPPING CART ---")
        for p in items:
            print(p[1],"Quantity:",p[3],"Total:", p[4])
            total_amount+=p[4]

        print("----------------------")
        print("Subtotal:Rs.",total_amount)

        if total_amount>1000:
            discount=total_amount * 10/100
            print("Discount Rate: 10%")
        else:
            discount=total_amount * 5/100
            print("Discount Rate: 5%")

        print("Discount:Rs.",discount)
        print("Final Amount:Rs.",total_amount-discount)
    db.close()

def checkout():

    db=mysql.connector.connect(
        host="localhost",
        user="root",
        password="bismillah",
        database="retail_billing_db"
    )

    cursor=db.cursor()
    cursor.execute("SELECT * FROM cart")
    items=cursor.fetchall()

    if not items:
        print("Cart Is Empty!")
        db.close()
        return

    customer_name=input("Enter Customer Name: ")

    subtotal=0

    for item in items:
        subtotal+=item[4]

    if subtotal>1000:
        discount_rate=10
    else:
        discount_rate=5

    discount=subtotal*discount_rate/100
    total=subtotal-discount

    sale_id=datetime.now().strftime("%Y%m%d%H%M%S")
    sale_date=datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        # Save sale details
        cursor.execute(
            "INSERT INTO sales VALUES (%s,%s,%s,%s,%s,%s)",
            (sale_id, sale_date, customer_name,
             subtotal, discount, total)
        )

        for item in items:
            product_id=item[0]
            quantity=item[3]
            price=item[2]
            line_total=item[4]

            # Check available stock
            cursor.execute(
                "SELECT stock FROM products WHERE product_id=%s",
                (product_id,)
            )

            result=cursor.fetchone()
            if result is None or result[0]<quantity:
                raise Exception("Not Enough Stock!")

            # Save sale item
            cursor.execute(
                """INSERT INTO sale_items
                (sale_id, product_id, quantity, unit_price, line_total)
                VALUES (%s,%s,%s,%s,%s)""",
                (sale_id, product_id, quantity, price, line_total))

            # Reduce stock
            cursor.execute(
                "UPDATE products SET stock=stock-%s WHERE product_id=%s",(quantity, product_id))

        # Empty cart
        cursor.execute("DELETE FROM cart")
        db.commit()

        print("\n========== INVOICE ==========")
        print("Sale ID:",sale_id)
        print("Date:",sale_date)
        print("Customer:",customer_name)
        print("-----------------------------")

        for item in items:
            print(item[1],"x",item[3],"=",item[4])

        print("-----------------------------")
        print("Subtotal:",subtotal)
        print("Discount:",discount_rate,"%")
        print("Discount Amount:",discount)
        print("Final Amount:",total)
        print("=============================")
        print("Invoice Generated Successfully!")

    except Exception as e:
        db.rollback()
        print("Invoice Failed:", e)
    db.close()


def show_invoice():

    db=connect_db()
    cursor=db.cursor()

    cursor.execute("SELECT * FROM sales ORDER BY sale_date DESC")
    sales=cursor.fetchall()

    if not sales:
        print("No Invoice Found!")
        db.close()
        return

    for sale in sales:
        print("\n========== INVOICE ==========")
        print("Sale ID:",sale[0])
        print("Date:",sale[1])
        print("Customer:",sale[2])
        print("-----------------------------")

        cursor.execute("""
            SELECT p.name, si.quantity, si.unit_price, si.line_total
            FROM sale_items si
            JOIN products p ON si.product_id = p.product_id
            WHERE si.sale_id = %s
        """,(sale[0],))

        items=cursor.fetchall()

        for item in items:
            print(item[0],"x",item[1],"=",item[3])

        print("-----------------------------")
        print("Subtotal:",sale[3])
        print("Discount:",sale[4])
        print("Final Amount:",sale[5])
        print("=============================")

    db.close()

def sales_report():

    db=connect_db()
    cursor=db.cursor()

    cursor.execute("""
        SELECT
            COUNT(*),
            SUM(subtotal),
            SUM(discount),
            SUM(total)
        FROM sales
    """)

    report=cursor.fetchone()

    print("\n======= SALES REPORT =======")
    print("Total Invoices:",report[0])
    print("Total Subtotal:Rs.",report[1] or 0)
    print("Total Discount:Rs.",report[2] or 0)
    print("Total Sales:Rs.",report[3] or 0)
    print("============================")

    db.close()

def export_sales_csv():

    db=connect_db()
    cursor=db.cursor()

    cursor.execute("SELECT * FROM sales")
    records=cursor.fetchall()

    if not records:
        print("No Sales Data Found!")
        db.close()
        return
    with open("sales_report.csv","w",newline="") as file:
        writer=csv.writer(file)
        writer.writerow([
            "Sale ID",
            "Sale Date",
            "Customer Name",
            "Subtotal",
            "Discount",
            "Total"
        ])
        writer.writerows(records)

    print("Sales Report Exported Successfully!")
    print("File Name:sales_report.csv")
    db.close()

def low_stock_report():
    db=connect_db()
    cursor=db.cursor()
    cursor.execute("""
        SELECT * FROM products
        WHERE stock<=reorder_level
    """)

    records=cursor.fetchall()

    print("\n======= LOW STOCK REPORT =======")
    if not records:
        print("All Products Have Sufficient Stock!")
    else:
        for p in records:
            print("Product ID:",p[0])
            print("Name:",p[1])
            print("Stock:",p[4])
            print("Reorder Level:",p[5])
            print("-------------------------")
    db.close()

def export_products_csv():

    db=connect_db()
    cursor=db.cursor()

    cursor.execute("SELECT * FROM products")
    records=cursor.fetchall()

    if not records:
        print("No Products Found!")
        db.close()
        return

    with open("products_report.csv","w",newline="") as file:
        writer=csv.writer(file)
        writer.writerow([
            "Product ID","Name","Category",
            "Price","Stock","Reorder Level"
        ])
        writer.writerows(records)

    print("Products CSV Exported Successfully!")
    db.close()

while True:
    print("\n--- RETAIL BILLING SYSTEM ---")
    print("1.Add Product")
    print("2.Display Products")
    print("3.Update Product")
    print("4.Delete Product")
    print("5.Add To Cart")
    print("6.View Cart")
    print("7.Generate Invoice")
    print("8.Show Invoice")
    print("9.Sales Report")
    print("10.Export Sales Report")
    print("11.Export Products CSV")
    print("12.Low Stock Report")
    print("13.Exit")

    choice=input("Enter Your Choice: ")

    if choice=="1":
        add_product()
    elif choice=="2":
        display_products()
    elif choice=="3":
        update_product()
    elif choice=="4":
        delete_product()
    elif choice=="5":
        add_to_cart()
    elif choice=="6":
        display_cart()
    elif choice=="7":
        checkout()
    elif choice=="8":
        show_invoice()
    elif choice=="9":
        sales_report()
    elif choice=="10":
        export_sales_csv()
    elif choice=="11":
        export_products_csv()
    elif choice=="12":
        low_stock_report()
    elif choice=="13":
        print("Thank You!")
        break
    else:
        print("Invalid Choice!")