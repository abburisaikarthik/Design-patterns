'''
Docstring for creation-designPatterns.prototype

The Prototype Pattern is a design pattern that allows for the creation of new objects by copying an existing object and modifying its state.
In simpler terms:
Imagine you already have a perfectly set-up object — like a well-written email template or a configured game character. 
Instead of building a new one every time (which can be repetitive and expensive), you just copy the existing one and 
make small adjustments. This is what the Prototype Pattern does. It allows you to create new objects by copying existing ones, 
saving time and resources.
'''

# Bad / violation of Prototype Pattern

from abc import ABC, abstractmethod

# Target Interface
# Abstract class to represent an Email Template
class EmailTemplate(ABC):
    @abstractmethod
    def set_content(self, content):
        pass

    @abstractmethod
    def send(self, to):
        pass

# A concrete email class, hardcoded
class WelcomeEmail(EmailTemplate):
    def __init__(self):
        self.subject = "Welcome to TUF+"
        self.content = "Hi there! Thanks for joining us."

    def set_content(self, content):
        self.content = content

    def send(self, to):
        print(f"Sending to {to}: [{self.subject}] {self.content}")

if __name__ == "__main__":
    # Create a welcome email
    email1 = WelcomeEmail()
    email1.send("user1@example.com")

    # Suppose we want a similar email with slightly different content
    email2 = WelcomeEmail()
    email2.set_content("Hi there! Welcome to TUF Premium.")
    email2.send("user2@example.com")

    # Yet another variation
    email3 = WelcomeEmail()
    email3.set_content("Thanks for signing up. Let's get started!")
    email3.send("user3@example.com")


# Good implementation of Prototype Pattern
import copy

# Defining the Prototype Interface
from abc import ABC, abstractmethod
import copy

class EmailTemplate(ABC):
    def clone(self):
        """Standardized cloning logic for all emails."""
        return copy.deepcopy(self)

    @abstractmethod
    def set_content(self, content):
        """Subclasses MUST implement this."""
        pass

    @abstractmethod
    def send(self, to):
        """Subclasses MUST implement this."""
        pass

class WelcomeEmail(EmailTemplate):
    def __init__(self):
        self.subject = "Welcome to TUF+"
        self.content = "Hi there! Thanks for joining us."

    def set_content(self, content):
        self.content = content

    def send(self, to):
        print(f"Sending to {to}: [{self.subject}] {self.content}")

# Template Registry to store and provide clones
class EmailTemplateRegistry:
    templates = {
        "welcome": WelcomeEmail(),
        # "discount": DiscountEmail(),
        # "feature-update": FeatureUpdateEmail(),
    }

    @staticmethod
    def get_template(type_):
        return EmailTemplateRegistry.templates[type_].clone()  # clone to avoid modifying original

# Driver code
if __name__ == "__main__":
    welcome_email1 = EmailTemplateRegistry.get_template("welcome")
    welcome_email1.set_content("Hi Alice, welcome to TUF Premium!")
    welcome_email1.send("alice@example.com")

    welcome_email2 = EmailTemplateRegistry.get_template("welcome")
    welcome_email2.set_content("Hi Bob, thanks for joining!")
    welcome_email2.send("bob@example.com")

    # Reuse the base WelcomeEmail structure, just changing dynamic content
