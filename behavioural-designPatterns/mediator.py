'''
Docstring for behavioural-designPatterns.mediator
The Mediator Pattern is a behavioral design pattern that defines an object that encapsulates how a set of objects interact.
This pattern promotes loose coupling by keeping objects from referring to each other explicitly,
and it lets you vary their interaction independently.

This means you can define a set of objects, encapsulate each one, and make them interchangeable.
The Mediator Pattern lets the objects vary independently from clients that use them.
'''

# Bad/Non-Pattern Implementation


# Class representing a User in a collaborative document editor
class User:
    def __init__(self, name):
        self.name = name
        self.others = []  # List of users that have access to this user

    # Method to add a collaborator to this user (grants access to the user)
    def addCollaborator(self, user):
        self.others.append(user)

    # Method to make a change to the document and notify all collaborators
    def makeChange(self, change):
        print(f"{self.name} made a change: {change}")
        for u in self.others:
            u.receiveChange(change, self)  # Notify each collaborator about the change

    # Method to receive a change notification from another user
    def receiveChange(self, change, from_user):
        print(f"{self.name} received: \"{change}\" from {from_user.name}")


# Client Code
if __name__ == "__main__":
    # Creating users
    alice = User("Alice")
    bob = User("Bob")
    charlie = User("Charlie")

    # Adding collaborators (Alice gives access to Bob and Charlie)
    alice.addCollaborator(bob)
    alice.addCollaborator(charlie)

    # Alice makes a change, notifying Bob and Charlie
    alice.makeChange("Updated the document title")

    # Bob makes a change, notifying Alice and Charlie
    bob.makeChange("Added a new section to the document")

# In the above non-pattern implementation, each User object maintains a list of other User objects it needs to notify about changes.
# This creates tight coupling between User objects, as they need to know about each other directly to communicate changes.
# As the number of users increases, the complexity of managing these direct relationships grows, making the system harder to maintain and extend.

# Good/Pattern Implementation


# Mediator Interface
class DocumentSessionMediator:
    def broadcastChange(self, change, sender):
        pass

    def join(self, user):
        pass


# Concrete Mediator Class
class CollaborativeDocument(DocumentSessionMediator):
    def __init__(self):
        self.users = []

    def join(self, user):
        self.users.append(user)

    def broadcastChange(self, change, sender):
        for user in self.users:
            if user != sender:
                user.receiveChange(change, sender)


# User Class
class User:
    def __init__(self, name, mediator):
        self.name = name
        self.mediator = mediator

    # Method for users to make a change
    def makeChange(self, change):
        print(f"{self.name} edited the document: {change}")
        self.mediator.broadcastChange(change, self)

    # Method to receive a change from another user
    def receiveChange(self, change, sender):
        print(f"{self.name} saw change from {sender.name}: \"{change}\"")


# Client Code
if __name__ == "__main__":
    doc = CollaborativeDocument()

    # Creating users
    alice = User("Alice", doc)
    bob = User("Bob", doc)
    charlie = User("Charlie", doc)

    # Joining the collaborative document
    doc.join(alice)
    doc.join(bob)
    doc.join(charlie)

    # Users making changes
    alice.makeChange("Added project title")
    bob.makeChange("Corrected grammar in paragraph 2")
