'''Turns the "invertory.csv" into private classes with various attributes related to
it's inventory status in a store-front'''

'''This file is used to in "product_inventory_management.py" to format a .csv (excel) file into "class Product" inventory items'''

'''Made by Riley; August 17th, 2025'''

class Inventory_Product:

    def __init__(self, product_id, name, category_index, quantity, price, reorder_level):
        '''Initializes object. Example: Product("A001", "TV", 0, 5, 299.99, 2)'''

        self.__product_id = product_id
        self.__name = name
        self.__category_index = int (category_index)
        self.__quantity = int (quantity)
        self.__price = float (price)
        self.__reorder_level = int (reorder_level)

    def needs_restock(self):
        '''checks stock level, if less then or equal reorder_level, return True'''
        
        if self.__quantity <= self.__reorder_level:
            return True
        else:
            return False

    def restock(self, amount):
        '''Increases product quantity by amount given'''
        
        self.__quantity += amount

    def sell(self, amount):
        '''If quantity >= amount, deduce amount from quantity, then returns a true or false if successful'''

        if self.__quantity >= amount:

            self.__quantity = self.__quantity - amount
            return True
        else:
            return False
        
    #getters

    def get_category_name(self):
        '''uses list to map int to its category_name'''

        categories_list =  ['Electronics', 'Clothing', 'Home', 'Grocery', 'Books', 'Toys', 'Sports', 'Beauty', 'Automotive', 'Others']

        category = categories_list[self.__category_index]

        return category
    
    def get_product_id(self):
        return self.__product_id
    
    def get_name(self):
        return self.__name
    
    def get_category(self):
        return self.__category_index
    
    def get_price(self):
        return self.__price
    
    def get_quantity(self):
        return self.__quantity
    
    def get_reorder_level(self):
        return self.__reorder_level

    #setters

    def set_product_id(self, product_id):
        '''sets a new product_id'''

        self.__product_id = product_id

    def set_name(self, name):
        '''sets a new name'''
        
        self.__name = name

    def set_category(self, category_index):
        '''sets a new category int'''
        
        self.__category_index = category_index

    def set_price(self, price):
        '''sets a new price'''
        
        self.__price = price

    def set_reorder_level(self, reorder_level):
        '''sets a new reorder_level'''
        
        self.__reorder_level = reorder_level

    def __str__(self):
        '''formatted string like: "A001 TV Electronics 10 299.99 $"'''
        
        return f"{self.__product_id} {self.__name} {self.get_category_name()} {self.__quantity} {self.__price} $"