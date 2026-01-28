'''
If S is a subtype of T, then objects of type T may be replaced with objects of type S without altering the 
correctness of the program.This means that any subclass should be substitutable for its parent class without 
breaking the functionality.
'''

# violation of liskov principle

# Rectangle class
class Rectangle:
    def __init__(self):
        self.width = 0
        self.height = 0

    def setWidth(self, w):
        self.width = w

    def setHeight(self, h):
        self.height = h

    def getArea(self):
        return self.width * self.height

# Square class extending the Rectangle class
class Square(Rectangle):
    def setWidth(self, w):
        self.width = w
        self.height = w  # makes it a square

    def setHeight(self, h):
        self.height = h
        self.width = h  # makes it a square

# Method to print the area of the given rectangle object
def printArea(r):
    r.setWidth(5)
    r.setHeight(10)
    print(r.getArea())  # Expected: 50 but Actual: 100

# Main section
if __name__ == "__main__":
    # Replacing object of Rectangle class with Square class
    r = Square()

    # Method call to print the area of the rectangle
    printArea(r)



# Use of Liskov Substitution Principle

# Notification class
class Notification:
    # method implementing send notification functionality 
    def sendNotification(self):
        print("Notification sent")

# Subclass of Notification class for Email Notification
class EmailNotification(Notification):
    def sendNotification(self):
        print("Email Notification sent")

# Subclass of Notification class for Text Notification
class TextNotification(Notification):
    def sendNotification(self):
        print("Text Notification sent")

# Main class
if __name__ == "__main__":
    ''' Replaced the Notification class object
    with one of its subclass' objects '''
    notification = EmailNotification()

    # Working code on the notification object
    notification.sendNotification()
