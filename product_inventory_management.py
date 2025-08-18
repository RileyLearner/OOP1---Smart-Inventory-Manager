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
import product

################################################################################

def load_products(filePath):
    '''Reads .csv file, converts into lines in object, appends to list. Returns all objects in list'''

    store_products = []

    with open(filePath) as file:

        file.readline() #skips header

        for row in file:

            item_traits = row.split(",")

            id = item_traits[0]
            name = item_traits[1]
            category_index = item_traits[2]
            quantity = item_traits[3]
            price = item_traits[4]
            reorder_level = item_traits[5]

            new_item = product.Inventory_Product(id, name, category_index, quantity, price, reorder_level)
            store_products.append(new_item)

    return store_products
    

def save_products(filename, products):
    '''Opens file in write mode, writes all changes to products in CSV file.'''


    pass

################################################################################

def print_menu():
    '''Displays main menu of operations to user; returns user input.'''
    print("\nInventory Management System")
    print("1. Search Products by Term")
    print("2. Add Product")
    print("3. Remove Product")
    print("4. Edit Product")
    print("5. Sell Product")
    print("6. Restock Product")
    print("7. Low Stock Report")
    print("8. Inventory Summary")
    print("9. List Products Under a Category")
    print("10. Search Product by ID")

    print("0. Save and Exit")

####################################################################

def add_product(products):
    ''''''
    pass

def remove_product(products):
    ''''''
    pass

def edit_product(products):
    ''''''
    pass

def sell_product(products):
    ''''''
    pass

def restock_product(products):
    ''''''
    pass

def low_stock_report(products):
    ''''''
    pass

############################################################

def search_product(inventory_items, term):
    '''Takes user's entered name, 
    check if name is in csv file (not case-sensitive). 
    Returns successful results, or fail message'''

    term = term.lower()
    matches = []

    for item in inventory_items:

        if item.get_name().lower() == term:
            matches.append(item)

    if matches:

        print_products(matches)

    else:
        print("Unable to find any matching results")

def inventory_summary(inventory_items):
    '''Displays summary statistics for total number of products and total quantity of all products combined.'''
    
    itemAmount = 0
    quantitySum = 0

    for item in inventory_items:
        itemAmount += 1
        quantitySum += item.get_quantity()

    print(f"The number of products listed is {itemAmount}, and {quantitySum} items are in our storage.")

def list_products_by_category(inventory_items, category_input):
    '''Takes user's entered category_name, 
    check if category is in csv file (not case-sensitive). 
    Returns successful results, or fail message'''
    category_input = category_input.lower()
    matches = []

    for item in inventory_items:

        if item.get_category_name().lower() == category_input:
            matches.append(item)

    if matches:

        print_products(matches)

    else:
        print("Unable to find any matching results")

def product_index(inventory_items, id):
    '''Search by user inputed ID; if found on csv file
        Displays item with following ID'''
    
    id = id.lower()
    matches = []

    for item in inventory_items:

        if item.get_product_id().lower() == id:
            matches.append(item)

    if matches:

        print_products(matches)

    else:
        print("Unable to find any matching results")


def print_products(matches):
    '''Take a list of product objects.
    Then displays the results in a table'''

    print("Found the following:")
    for item in matches:

        print(f"- {item.get_name()} (ID: {item.get_product_id()}; Category: {item.get_category_name()}; Price: {item.get_price()}; Quantity: {item.get_quantity()}); Restock Level: {item.get_reorder_level()}")

#############################################################

def main():

    fileName = "inventory.csv"
    base_dir = os.path.dirname(__file__)  

    csvPath = os.path.join(base_dir, fileName)
    inventory_items = load_products(csvPath)

    while True:
        print_menu()
        choice = input("Enter choice: ")
        print()

        if choice == "1": #Search by Term
            term = input ("Enter Product's Name: ")
            search_product(inventory_items, term)

        elif choice == "2": #add products
            add_product(inventory_items)
            
        elif choice == "3": #remove products
            remove_product(inventory_items)

        elif choice == "4": #edit product
            edit_product(inventory_items)

        elif choice == "5": #sell product
            sell_product()

        elif choice == "6": #restock products
            restock_product(inventory_items)
        
        elif choice == "7": #Low stock report
            low_stock_report(inventory_items)
        
        elif choice == "8": #Inventory Summary
            inventory_summary(inventory_items)

        elif choice == "9": #List Products under a Category
            category = input("Enter the category name: ")
            list_products_by_category(inventory_items, category)

        elif choice == "10": #Search by ID
            id = input("Enter a product's ID: ")
            product_index(inventory_items, id)

        elif choice == "0": #save changes to .csv file, then ends program
            save_products(fileName, inventory_items)
            print('File saved, ending program.')
            break

        else:
            print("Invalid input")


if True:
    main()