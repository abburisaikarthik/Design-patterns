'''
Docstring for creation-designPatterns.singleton

solves the problem of creating a single instance of a class

The Singleton Pattern is a design pattern that ensures a class has only one instance, and provides a global point of access to it.
'''


'''
the fields inside a class is specific to it's instance. but here all the instances of a class share the same field 
because the same instance is returned.
'''
# There are 2 types of Singleton Patterns
# 1. Eager Singleton (late initialization i.e when the class is used)
# 2. Lazy Singleton (early initialization i.e when the class is imported)

# Class implementing Eager Loading
class singleton:

    __instance = object.__new__(object)

    def __new__(cls):
        return cls.__instance

s1 = singleton()
print(s1)
s2 = singleton()
print(s1 is s2)


# Class implementing Lazy Loading
class singleton:

    __instance = None

    def __new__(cls):
        if cls.__instance is None:
            cls.__instance = object.__new__(cls)
        return cls.__instance
    
s1 = singleton()
print(s1)
s2 = singleton()
print(s1 is s2)