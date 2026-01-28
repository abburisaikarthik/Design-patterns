'''
Docstring for structural-designPatterns.composite

The Composite Pattern is a structural design pattern that allows you to compose objects into a tree-like structure.

It provides a way to treat individual objects and compositions of objects uniformly, 
making it easier to manage and work with complex hierarchies of objects.
'''

# Bad / violation of Composite Pattern
# Represents a single product
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def getPrice(self):
        return self.price

    def display(self, indent):
        print(f"{indent}Product: {self.name} – ₹{self.price}")


# Represents a bundle of products
class ProductBundle:
    def __init__(self, bundleName):
        self.bundleName = bundleName
        self.products = []

    def addProduct(self, product):
        self.products.append(product)

    def getPrice(self):
        return sum(product.getPrice() for product in self.products)

    def display(self, indent):
        print(f"{indent}Bundle: {self.bundleName}")
        for product in self.products:
            product.display(indent + "  ")


# Main logic
if __name__ == "__main__":
    # Individual Items
    book = Product("Book", 500)
    headphones = Product("Headphones", 1500)
    charger = Product("Charger", 800)
    pen = Product("Pen", 20)
    notebook = Product("Notebook", 60)

    # Bundle: iPhone Combo
    iphoneCombo = ProductBundle("iPhone Combo Pack")
    iphoneCombo.addProduct(headphones)
    iphoneCombo.addProduct(charger)

    # Bundle: School Kit
    schoolKit = ProductBundle("School Kit")
    schoolKit.addProduct(pen)
    schoolKit.addProduct(notebook)

    # Add to cart logic
    cart = [book, iphoneCombo, schoolKit]

    # Display Cart
    total = 0
    print("Cart Details:\n")

    for item in cart:
        if isinstance(item, Product):
            item.display("  ")
            total += item.getPrice()
        elif isinstance(item, ProductBundle):
            item.display("  ")
            total += item.getPrice()

    print(f"\nTotal Price: ₹{total}")
# here in the above code we need to handle the cart items based on their type.
# Instead we can use composite pattern to handle the cart items

# good implementation of Composite Pattern
from abc import ABC, abstractmethod

# Interface for items that can be added to the cart
class CartItem(ABC):
    @abstractmethod
    def getPrice(self):
        pass

    @abstractmethod
    def display(self, indent):
        pass

# Product class implementing CartItem
class Product(CartItem):
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def getPrice(self):
        return self.price

    def display(self, indent):
        print(f"{indent}Product: {self.name} – ₹{self.price}")

# ProductBundle class implementing CartItem
class ProductBundle(CartItem):
    def __init__(self, bundleName):
        self.bundleName = bundleName
        self.items = []

    def addItem(self, item):
        self.items.append(item)

    def getPrice(self):
        return sum(item.getPrice() for item in self.items)

    def display(self, indent):
        print(f"{indent}Bundle: {self.bundleName}")
        for item in self.items:
            item.display(indent + "  ")

# Main logic
if __name__ == "__main__":
    # Individual Products
    book = Product("Atomic Habits", 499)
    phone = Product("iPhone 15", 79999)
    earbuds = Product("AirPods", 15999)
    charger = Product("20W Charger", 1999)

    # Combo Deal
    iphoneCombo = ProductBundle("iPhone Essentials Combo")
    iphoneCombo.addItem(phone)
    iphoneCombo.addItem(earbuds)
    iphoneCombo.addItem(charger)

    # Back to School Kit
    schoolKit = ProductBundle("Back to School Kit")
    schoolKit.addItem(Product("Notebook Pack", 249))
    schoolKit.addItem(Product("Pen Set", 99))
    schoolKit.addItem(Product("Highlighter", 149))

    # Add everything to cart
    cart = [book, iphoneCombo, schoolKit]

    # Display cart
    print("Your Amazon Cart:")
    total = 0
    for item in cart:
        item.display("  ")
        total += item.getPrice()

    print(f"\nTotal: ₹{total}")
