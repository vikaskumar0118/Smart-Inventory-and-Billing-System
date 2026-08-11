# import psycopg2
from Database import conn

class Sales:
    def __init__(self):
        # self.name = name
        # self.contact = contact
        pass

    @staticmethod
    def create_table():
        cur = conn.cursor()
        cur.execute(
            """ CREATE TABLE IF NOT EXISTS sales(
            id SERIAL PRIMARY KEY,
            customer_id INTEGER NOT NULL,
            date DATE NOT NULL,
            total_amount DECIMAL(10,2) NOT NULL,
            CONSTRAINT fk_sales_customer
                FOREIGN KEY (customer_id)
                REFERENCES customers(id)
                ON DELETE CASCADE
            )"""
        )
        conn.commit()
        cur.close()

    @staticmethod
    def insert_sale(customer_id, date, total_amount):

        cur = conn.cursor()
        cur.execute(
            """ INSERT INTO sales(customer_id, date, total_amount)
            VALUES(%s,%s,%s)""",
            (customer_id, date, total_amount),
        )
        conn.commit()
        cur.close()

    @staticmethod
    def update_sale(sale_id, customer_id= None, date=None, total_amount=None):
        cur = conn.cursor()
        cur.execute("SELECT * FROM sales WHERE id = %s",(sale_id,))
        sale = cur.fetchone()

        if not sale:
            print("---Sale not Found!---")
            cur.close()
            return
        
        update_fields = []
        if customer_id:
            update_fields.append(f"customer_id = '{customer_id}'")
        if date:
            update_fields.append(f"date = '{date}'")
        if total_amount:
            update_fields.append(f"total_amount = '{total_amount}'")

        update_query = f"UPDATE sales SET {','.join(update_fields)} WHERE id = %s"

        cur.execute(update_query,(sale_id,))

        conn.commit()
        cur.close()

    @staticmethod
    def delete_sale(sale_id):
        cur = conn.cursor()
        cur.execute(
            "DELETE FROM sales WHERE id = %s",
            (sale_id),
        )
        conn.commit()
        cur.close()

    @staticmethod
    def view_sales():
        cur = conn.cursor()
        cur.execute("SELECT * FROM sales")
        sales = cur.fetchall()
        conn.commit()
        cur.close()
        return sales
    
    @staticmethod
    def view_sales_by_id(sale_id):
        cur = conn.cursor()
        cur.execute("SELECT * FROM sales WHERE id = %s", (sale_id))
        sales = cur.fetchall()
        cur.close()
        return sales
    
    @staticmethod
    def generate_bill(sale_id):
        cur = conn.cursor()
        cur.execute("SELECT * FROM Sales WHERE id = %s", (sale_id))
        sale_items = cur.fetchall()
        total_amount = 0
        for item in sale_items:
            total_amount += item[4] * item[3]

        cur.close()
        return total_amount
    
# Analytical  Queries

    @staticmethod
    def total_sale_by_date(start_date, end_date):
        cur = conn.cursor()
        cur.execute("SELECT SUM(total_amount) FROM sales WHERE date BETWEEN %s and %s", (start_date,end_date))
        total_sales = cur.fetchone()
        cur.close()
        return total_sales
    
    @staticmethod
    def get_top_selling_products():
        cur = conn.cursor()
        cur.execute(
            """SELECT product_id, SUM(quantity) AS total_products
            FROM sale_items 
            GROUP BY product_id 
            ORDER BY total_quantity DESC 
            LIMIT 5 """
        )
        total_products = cur.fetchall()
        cur.close()
        return total_products
    
    @staticmethod
    def get_sales_by_customer(customer_id):
        cur = conn.cursor()
        cur.execute("SELECT * FROM sales WHERE customer_id = %s", (customer_id))
        sales = cur.fetchall()
        cur.close()
        return sales
    
    
    @staticmethod
    def sale_menu():
        while True:
            print("=====================================")
            print("<<<<<<< SALES MANAGEMENT MENU >>>>>>>")
            print("=====================================")
            print("1. Create Sale Table")
            print("2. Insert Sale")
            print("3. Update Sale")
            print("4. Delete Sale")
            print("5. View All Sales")
            print("6. View Sale By ID")
            print("7. Generate Bill")
            print("8. Total Sales by Date")
            print("9. Top 5 Selling Products")
            print("6. Get Sales By Customer")
            print("0. Exit Sales...")
            print("=====================================")



            choice = input("Enter Choice: ")

            if choice == "1":
                Sales().create_table()
                print("<<<<<<< Sales Table Created >>>>>>>")
            
            elif choice == "2":
                customer_id = input("Enter Customer id: ")
                date = input("Enter Sale Date: ")               
                total_amount = input("Enter Sale Amount: ")               

                Sales().insert_sale(customer_id, date, total_amount)
                print("<<<<<<< Sale Inserted >>>>>>>")
            
            elif choice == "3":
                customer_id = input("Enter Customer id: ")
                date = input("Enter Sale Date: ")               
                total_amount = input("Enter Sale Amount: ")  

                Sales().update_sale(customer_id, date, total_amount)
                print("<<<<<<< Sale Updated >>>>>>>")

            elif choice == "4":
                sale_id = (input("Enter Sale id: "))
                Sales().delete_sale(sale_id)
                print("<<<<<<< Sale Deleted >>>>>>>")

            elif choice == "5":
                sales = Sales().view_sales()
                print(sales)
                print("<<<<<<< Sales Fetched >>>>>>>")

            elif choice == "6":
                sale_id = (input("Enter Sale id: "))
                sale = Sales().view_Sales_by_id(sale_id)
                print(sale)
                print("<<<<<<< Sale Fetched! >>>>>>>")

            elif choice == "7":
                sale_id = (input("Enter Sale id: "))
                bill = Sales().generate_bill(sale_id)
                print(bill)
                print("<<<<<<< Bill Fetched! >>>>>>>")

            elif choice == "8":
                start_date = (input("Enter Start Date: "))
                end_date = (input("Enter End Date: "))
                bill = Sales().total_sale_by_date(start_date, end_date)
                print(sales)
                print("<<<<<<< Total Sales Fetched! >>>>>>>")

            elif choice == "9":
                products = Sales().get_top_selling_products()
                print(products)
                print("<<<<<<< Top Products Fetched! >>>>>>>")

            elif choice == "10":
                customer_id = input("Enter Customer id: ")
                products = Sales().get_sales_by_customer(customer_id)
                print(sales)
                print("<<<<<<< Customer Sales Fetched! >>>>>>>")

            elif choice == "0":
                print("Exiting...")
                break
                
            else:
                print("Invalid Choice. Please try Again")

# if __name__ == "__main__":
#     sale = Sales()
#     sale.sale_menu()