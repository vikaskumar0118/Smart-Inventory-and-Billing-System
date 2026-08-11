# import psycopg2
from Database import conn

class Products:
    def __init__(self):
        # self.name = name
        # self.contact = contact
        pass

    @staticmethod
    def create_table():
        cur = conn.cursor()
        cur.execute(
            """ CREATE TABLE IF NOT EXISTS products(
            id SERIAL PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            description TEXT NOT NULL,
            price Decimal(10, 2) NOT NULL,
            quantity INTEGER NOT NULL
            )"""
        )
        conn.commit()
        cur.close()

    @staticmethod
    def insert_product(name, description, price, quantity):

        cur = conn.cursor()
        cur.execute(
            """ INSERT INTO products(name, description, price, quantity)
            VALUES(%s,%s,%s,%s)""",
            (name, description, price, quantity),
        )
        conn.commit()
        cur.close()

    @staticmethod
    def update_product(product_id, name=None, description=None, price=None, quantity=None):
        cur = conn.cursor()
        cur.execute("SELECT * FROM products WHERE id = %s",(product_id,))
        product = cur.fetchone()

        if not product:
            print("---product not Found!---")
            cur.close()
            return
        
        update_fields = []
        if name:
            update_fields.append(f"name = '{name}'")
        if description:
            update_fields.append(f"description = '{description}'")
        if price:
            update_fields.append(f"price = '{price}'")
        if quantity:
            update_fields.append(f"quantity = '{quantity}'")

        update_query = f"UPDATE products SET {','.join(update_fields)} WHERE id = %s"

        cur.execute(update_query,(product_id,))

        conn.commit()
        cur.close()

    @staticmethod
    def delete_product(product_id):
        cur = conn.cursor()
        cur.execute(
            "DELETE FROM products WHERE id = %s",
            (product_id,)
        )
        conn.commit()
        cur.close()

    @staticmethod
    def view_products():
        cur = conn.cursor()
        cur.execute("SELECT * FROM products")
        products = cur.fetchall()
        conn.commit()
        cur.close()
        return products
    
    @staticmethod
    def view_products_by_id(product_id):
        cur = conn.cursor()
        cur.execute("SELECT * FROM products WHERE id = %s", (product_id,))
        products = cur.fetchone()
        cur.close()
        return products
    
    @staticmethod
    def product_menu():
        while True:
            print("=======================================")
            print("<<<<<<< PRODUCT MANAGEMENT MENU >>>>>>>")
            print("=======================================")
            print("1. Create Product Table")
            print("2. Insert Product")
            print("3. Update Product")
            print("4. Delete Product")
            print("5. View All Products")
            print("6. View Product By ID")
            print("0. Exit Products...")
            print("=======================================")

            choice = input("Enter Choice: ")

            if choice == "1":
                Products().create_table()
                print("<<<<<<< Product Table Created >>>>>>>")
            
            elif choice == "2":
                name = input("Enter product name: ")
                description = input( "Enter product description : ")
                price = input( "Enter product price : ")
                quantity = input( "Enter product quantity : ")

                Products().insert_product(name, description, price, quantity)
                print("<<<<<<< Product Inserted >>>>>>>")
            
            elif choice == "3":
                product_id = (input("Enter product id: "))
                name = input("Enter product name: ")
                description = input( "Enter product description: ")
                price = input( "Enter product price : ")
                quantity = input( "Enter product quantity : ")
                Products().update_product(product_id, name, description, price, quantity)
                print("<<<<<<< Product Updated >>>>>>>")

            elif choice == "4":
                product_id = (input("Enter product id: "))
                Products().delete_product(product_id)
                print("<<<<<<< Product Deleted >>>>>>>")

            elif choice == "5":
                products = Products().view_products()
                print(products)
                print("<<<<<<< Product Fetched >>>>>>>")

            elif choice == "6":
                product_id = (input("Enter product id: "))
                product = Products().view_products_by_id(product_id)
                print(product)
                print("<<<<<<< Product Fetched >>>>>>>")

            elif choice == "0":
                print("Exiting...")
                break
                
            else:
                print("Invalid Choice. Please try Again")

# if __name__ == "__main__":
#     product = Products()
#     product.product_menu()