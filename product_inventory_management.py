'''This is smart inventory management tool, design to update an older manually system.
This tool will be able to:
    Add, edit and search product details
    restock and sell inventory
    generate reports on low-stock items
    persistent storage using file input/output'''

'''The code reads/edits a .csv file for all the inventory items, which are turned
into objects uses "product.py"; the object structure is: 
"ID,Name,Category Index,Quantity,Price,Reorder Level" '''

'''Made by Riley; August 18th, 2025'''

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

    with open(filename, "w") as file:

        file.write("ID,Name,Category Index,Quantity,Price,Reorder Level\n")

        for product_item in products:
            row = f"{product_item.get_product_id()},{product_item.get_name()},{product_item.get_category()},{product_item.get_quantity()},{product_item.get_price()},{product_item.get_reorder_level()}\n"
            file.write(row)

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

#################################################################### Common Functions

def checkInt(message):

    inputNumberFlag = True

    while inputNumberFlag:
        num = input(message)

        if num.isdigit():

            num = int (num)
            inputNumberFlag = False

        else:
            print("Not a valid number. Re-enter input.")

    return num

def checkPrice(message):

    inputNumberFlag = True

    while inputNumberFlag:
        price = input(message)

        num = price.split('.', 1)
        isFloatFlag = True

        for i in num: #this checks if all the elements of the list are ints

            if not i.isdigit(): 
                isFloatFlag = False

        if isFloatFlag:
            
            price = float (price)
            inputNumberFlag = False

        else:
            print("Not a decimal input. Re-enter input.")

    return price

#################################################################### modify csv

def add_product(inventory_items):
    '''Prompts the user to enter new product details (ID, name, category, price, reorder level), makes sure all input are valid;
    creates a new Product object, and appends it to the product list. (DOESN"T SAVED TO FILE)'''
    

    id = input("Enter product ID: ")
    name = input("Enter product name: ")

    needIndexFlag = True
    
    while needIndexFlag:
        
        category_index = checkInt("Enter category index: ")

        if category_index >= 0 and category_index <= 9:
            needIndexFlag = False
        else:
            print("Number must be between 0-9. Re-enter input.")
        

    quantity = checkInt("Enter quantity: ")

    price = checkPrice("Enter price: ")

    reorder_level = checkInt("Enter reorder_level: ")

    newItem = product.Inventory_Product(id, name, category_index, quantity, price, reorder_level)

    inventory_items.append(newItem)

    return inventory_items

def remove_product(inventory_items):
    '''Prompts the user for a product ID,
    searches for the product in the list, and removes it if found. 
    Displays a message if the product does not exist.'''

    product_id = input ("Enter the product's ID: ")

    product_id = product_id.lower()
    matches = []

    for item in inventory_items:

        if item.get_product_id().lower() == product_id:
            matches.append(item)

    if matches:

        inventory_items.remove(matches[0])
        print(f"Product {matches[0].get_name()} has been removed.")

    else:
        print("No matching ID")

    return inventory_items


def edit_product(inventory_items):
    '''Allows the user to modify existing product details (except quantity)
        by entering a valid product ID and updating the relevant attributes.'''
    
    product_id = input ("Enter the product's ID: ")

    product_id = product_id.lower()
    matches = []

    for item in inventory_items:

        if item.get_product_id().lower() == product_id:
            matches.append(item)        

    if matches:

        product = matches[0]

        print(f"Editing: {product.get_name()} (ID: {product.get_product_id()}; Category: {product.get_category_name()} [{product.get_category()}]; Price: {product.get_price()}; Quantity: {product.get_quantity()}; Restock Level: {product.get_reorder_level()})")

        # Prompt for new info
        wishChanged = input("Change Name? [y/n]: ").lower().strip()
        if wishChanged == "y":
            new_name = input("Enter new name: ")
            product.set_name(new_name)

        wishChanged = input("Change Category? [y/n]: ").lower().strip()
        if wishChanged == "y":
            new_category_index = checkInt("Enter new category index: ")

            if new_category_index >= 0 and new_category_index <= 9:
                product.set_category(new_category_index)
            else:
                print("Number must be 0-9, skipping change.")

        wishChanged = input("Change Price? [y/n]: ").lower().strip()
        if wishChanged == "y":
            new_price = checkPrice("Enter new price: ")
            product.set_price(new_price)

        wishChanged = input("Change Reorder Level? [y/n]: ").lower().strip()
        if wishChanged == "y":
            new_reorder = checkInt(f"Enter new reorder level [{product.get_reorder_level()}]: ")
            product.set_reorder_level(new_reorder)

        print("Item has been Updated")

    else:
        print("No matching ID")


def sell_product(inventory_items):
    '''Prompts the user for a product ID and quantity to sell. 
    If enough stock exists, reduces the quantity and confirms the sale; 
    otherwise, displays an error message.'''
    
    
    product_id = input ("Enter the product's ID: ")

    product_id = product_id.lower()
    matches = []

    for item in inventory_items:

        if item.get_product_id().lower() == product_id:
            matches.append(item)        

    if matches:

        needSellAmount = True

        while needSellAmount:
            sell_quantity = checkInt("Enter the amount to sell: ")

            can_sell = matches[0].sell(sell_quantity)

            if can_sell:

                print(f"{matches[0].get_name()} has sold {sell_quantity} stock; Remaining Stock: {matches[0].get_quantity()}")
                needSellAmount = False
            
            else:
                print("Can't sell, stock under the desired amount.")
    else:
        print("No matching ID")


def restock_product(inventory_items):
    '''Prompts the user for a product ID and amount to restock. 
    Increases the product's quantity by the specified amount.'''
    
    product_id = input ("Enter the product's ID: ")

    product_id = product_id.lower()
    matches = []

    for item in inventory_items:

        if item.get_product_id().lower() == product_id:
            matches.append(item)

    if matches:
        product = matches[0]

        restock_amount = checkInt("Enter the amount to restock: ")

        product.restock(restock_amount) 

        print(f"{product.get_name()}'s quantity is now at {product.get_quantity()}")

    else:
            print("No matching ID")

########################################################## Reports

def low_stock_report(inventory_items):
    '''Scans all products and displays those with quantity less than or equal to their reorder level. Used to identify items that need restocking.vel'''
    matches = []

    for item in inventory_items:

        if item.needs_restock():
            matches.append(item)

    if matches:

        print_products(matches)

    else:
        print("All items are above restock levels")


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

        print(f"- {item.get_name()} (ID: {item.get_product_id()}; Category: {item.get_category_name()}; Price: {item.get_price()}; Quantity: {item.get_quantity()}; Restock Level: {item.get_reorder_level()})")

#############################################################

def main():

    fileName = "inventory.csv"
    base_dir = os.path.dirname(__file__)  

    csvPath = os.path.join(base_dir, fileName)
    inventory_items = load_products(csvPath)
    workingFlag = True

    while workingFlag:
        print_menu()
        choice = input("Enter choice: ")
        print()

        if choice == "1": #Search by Term
            term = input ("Enter Product's Name: ")
            search_product(inventory_items, term)

        elif choice == "2": #add products
            inventory_items = add_product(inventory_items)
            
        elif choice == "3": #remove products
            inventory_items = remove_product(inventory_items)

        elif choice == "4": #edit product
            edit_product(inventory_items)

        elif choice == "5": #sell product
            sell_product(inventory_items)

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
            save_products(csvPath, inventory_items)
            print('File saved, ending program.')
            workingFlag = False

        else:
            print("Invalid input")

main()