import Database 
from Customers import Customers
from Products import Products
from Sales import Sales

def main_menu():
    while True:
        print("==========================================")
        print("<<< SMART INVENTORY AND BILLING SYSTEM >>>")
        print("==========================================")
        print("1. Customers Management")
        print("2. Products Management")
        print("3. Sales Management")
        print("4. Exit Application")
        print("==========================================")

        choice = input("Select a option: ")

        if choice == "1":
            Customers.customer_menu()
        elif choice == "2":
            Products.product_menu()
        elif choice == "3":
            Sales.sale_menu()
        elif choice == "4":
            print("Exiting Application...pi")
            break
        else:
            print("Invalid Choice. Please Try Again")

if __name__ == "__main__":
    main_menu()