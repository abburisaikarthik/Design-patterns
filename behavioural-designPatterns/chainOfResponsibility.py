'''
Docstring for behavioural-designPatterns.chainOfResponsibility
The Chain of Responsibility Pattern is a behavioral design pattern that allows an object to pass a request along a chain of potential handlers 
until one of them handles the request.

This means that instead of having a single handler for a request, multiple handlers are linked together in a chain.
Each handler in the chain has the opportunity to process the request or pass it to the next handler in line.
'''

# Bad/Non-Pattern Implementation
# SupportService class: Handles different types of support requests
class SupportService:

    # Method to handle the support request based on the type of issue
    def handle_request(self, type):
        if type == "general":
            print("Handled by General Support")
        elif type == "refund":
            print("Handled by Billing Team")
        elif type == "technical":
            print("Handled by Technical Support")
        elif type == "delivery":
            print("Handled by Delivery Team")
        else:
            print("No handler available")

# Main function: Entry point to test the chain of responsibility pattern
if __name__ == "__main__":
    # Create an instance of SupportService
    support_service = SupportService()
    
    # Test with different types of requests
    support_service.handle_request("general")
    support_service.handle_request("refund")
    support_service.handle_request("technical")
    support_service.handle_request("delivery")
    support_service.handle_request("unknown")


# Good/Pattern Implementation
# Abstract class defining the SupportHandler
class SupportHandler:
    def __init__(self):
        self.next_handler = None

    # Method to set the next handler in the chain
    def set_next_handler(self, next_handler):
        self.next_handler = next_handler

    # Abstract method to handle the request
    def handle_request(self, request_type):
        raise NotImplementedError


# Concrete Handler for General Support
class GeneralSupport(SupportHandler):
    def handle_request(self, request_type):
        if request_type.lower() == "general":
            print("GeneralSupport: Handling general query")
        elif self.next_handler:
            self.next_handler.handle_request(request_type)


# Concrete Handler for Billing Support
class BillingSupport(SupportHandler):
    def handle_request(self, request_type):
        if request_type.lower() == "refund":
            print("BillingSupport: Handling refund request")
        elif self.next_handler:
            self.next_handler.handle_request(request_type)


# Concrete Handler for Technical Support
class TechnicalSupport(SupportHandler):
    def handle_request(self, request_type):
        if request_type.lower() == "technical":
            print("TechnicalSupport: Handling technical issue")
        elif self.next_handler:
            self.next_handler.handle_request(request_type)


# Concrete Handler for Delivery Support
class DeliverySupport(SupportHandler):
    def handle_request(self, request_type):
        if request_type.lower() == "delivery":
            print("DeliverySupport: Handling delivery issue")
        elif self.next_handler:
            self.next_handler.handle_request(request_type)
        else:
            print("DeliverySupport: No handler found for request")


# Client Code
if __name__ == "__main__":
    general = GeneralSupport()
    billing = BillingSupport()
    technical = TechnicalSupport()
    delivery = DeliverySupport()

    # Setting up the chain: general -> billing -> technical -> delivery
    general.set_next_handler(billing)
    billing.set_next_handler(technical)
    technical.set_next_handler(delivery)

    # Testing the chain of responsibility with different request types
    general.handle_request("refund")
    general.handle_request("delivery")
    general.handle_request("unknown")
