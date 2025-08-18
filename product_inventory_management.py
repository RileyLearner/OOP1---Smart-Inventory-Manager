'''This is smart inventory management tool, design to update an older manually system.
This tool will be able to:
    Add, edit and search product details
    restock and sell inventory
    generate reports on low-stock items
    persistent storage using file input/output'''

'''The code reads/edits a .csv file for all the inventory items, which are turned
into objects uses "product.py"; the object structure is: 
"ID,Name,Category Index,Quantity,Price,Reorder Level" '''

'''Made by Riley; August 17th, 2025'''

import os

################################################################################

def load_products(filename):
    '''Reads .csv file, converts into product obj. Returns all objects in list'''

    # store_products = []

    # with open(filename) as file:
    #     print(file)

    # return store_products
    

def save_products(filename, products):
    '''Opens file in write mode, writes each product as line in CSV format.'''
    pass

################################################################################

def print_menu():
    '''Displays main menu of operations to user; returns user input.'''
    print("\nInventory Management System")
    print("1. List All Products")
    print("2. Search for Product Name")
    print("3. Add Product")
    print("4. Remove Product")
    print("5. Sell Product")
    print("6. Restock Product")
    print("7. Low Stock Report")
    print("8. Save and Exit")

####################################################################

def add_product(products):
    pass

def remove_product(products):
    pass

def edit_product(products):
    pass

def sell_product(products):
    pass

def restock_product(products):
    pass

############################################################

def search_product(products, term):
    ''''''
    pass

def low_stock_report(products):
    pass

def inventory_summary(products):
    pass

def list_products_by_category(products):
    pass

def product_index(products):
    pass

#############################################################

def main():

    fileName = "inventory.csv"
    products = load_products(fileName)

    while True:
        print_menu()
        choice = input("Enter choice: ")

        if choice == "1": #list all products
            for p in products:
                print(products)
        
        elif choice == "2": #Search for product using term
            searchTerm = input ('Enter Name: ')
            result = search_product(products, searchTerm)

            if result:
                for i in result:
                    print(i)
            else:
                print("No Results Found")

        elif choice == "3": #add a product
            add_product(products)

        elif choice == "4": #remove a product
            remove_product(products)

        elif choice == "5": #deduct a product's quantity
            sell_product(products)

        elif choice == "6": #add to a product's quantity
            restock_product(products)
        
        elif choice == "7": #reports on all product's under the reorder level
            low_stock_report(products)

        elif choice == "8": #save changes to .csv file, then ends program
            save_products(fileName, products)
            print('File saved, ending program.')
            break
        else:
            print("Invalid input")


if True:
    main()