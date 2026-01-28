'''
Docstring for structural-designPatterns.flyweight

The Flyweight Pattern is a structural design pattern that allows you to share objects that have similar behavior but different external state.

It is often used to optimize memory usage by sharing objects that are likely to be accessed frequently.
'''

# Bad / violation of Flyweight Pattern

# ================ Tree Class =================
class Tree:
    # Attributes that keep on changing 
    def __init__(self, x, y, name, color, texture):
        self.x = x
        self.y = y

        # Attributes that remain constant
        self.name = name
        self.color = color
        self.texture = texture

    def draw(self):
        print(f"Drawing tree at ({self.x}, {self.y}) with type {self.name}")

# ================ Forest Class =================
class Forest:
    def __init__(self):
        self.trees = []

    def plant_tree(self, x, y, name, color, texture):
        tree = Tree(x, y, name, color, texture)
        self.trees.append(tree)

    def draw(self):
        for tree in self.trees:
            tree.draw()

# =============== Client Code ==================
if __name__ == "__main__":
    forest = Forest()

    # Planting 1 million trees
    for i in range(1000000):
        forest.plant_tree(i, i, "Oak", "Green", "Rough")

    print("Planted 1 million trees.")

'''
In the above code, we have a Forest class that has a list of trees. where 1 million trees have same name, color and texture.
This is a violation of Flyweight Pattern because we are creating 1 million objects.
we can use Flyweight pattern and create a virtual interface to the Tree class and provide the shared behavior without modifying the Tree class.
'''

# Good implementation of Flyweight Pattern
# ============= TreeType Class ================
class TreeType:
    # Properties that are common among all trees of this type
    def __init__(self, name, color, texture):
        self.name = name
        self.color = color
        self.texture = texture

    def draw(self, x, y):
        print(f"Drawing {self.name} tree at ({x}, {y})")

# ================ Tree Class =================
class Tree:
    # Attributes that keep on changing 
    def __init__(self, x, y, tree_type):
        self.x = x
        self.y = y

        # Attributes that remain constant
        self.tree_type = tree_type

    def draw(self):
        self.tree_type.draw(self.x, self.y)

# ============ TreeFactory Class ==============
class TreeFactory:
    tree_type_map = {}

    @staticmethod
    def get_tree_type(name, color, texture):
        key = f"{name} - {color} - {texture}"
        if key not in TreeFactory.tree_type_map:
            TreeFactory.tree_type_map[key] = TreeType(name, color, texture)
        return TreeFactory.tree_type_map[key]

# ================ Forest Class =================
class Forest:
    def __init__(self):
        self.trees = []

    def plant_tree(self, x, y, name, color, texture):
        tree_type = TreeFactory.get_tree_type(name, color, texture)
        tree = Tree(x, y, tree_type)
        self.trees.append(tree)

    def draw(self):
        for tree in self.trees:
            tree.draw()

# =============== Client Code ==================
if __name__ == "__main__":
    forest = Forest()

    # Planting 1 million trees
    for i in range(1000000):
        forest.plant_tree(i, i, "Oak", "Green", "Rough")

    print("Planted 1 million trees.")
