'''
Docstring for structural-designPatterns.adapter

The Adapter Pattern is a structural design pattern that allows objects with incompatible interfaces to collaborate by
 converting the interface of one object to match the interface of another object.

It acts as a bridge between the Target interface (expected by the client) and the Adaptee (an existing class with a different interface). 
This structural wrapping enables integration and compatibility across diverse systems.
'''

# Bad / violation of Adapter Pattern

from abc import ABC, abstractmethod

# Target Interface
# Abstract class to represent a User
class paymentGateway(ABC):
    @abstractmethod
    def makePayment(self):
        pass
class payUGateway(paymentGateway):
    def makePayment(self):
        print("Payment made with PayU")

class razorPayApi:
    def pay(self):
        print("Payment made with Razorpay")

class checkoutService:
    def __init__(self, paymentGateway):
        self.paymentGateway = paymentGateway
        

    def checkout(self):
        self.paymentGateway.makePayment()
if __name__ == "__main__":
    checkoutService = checkoutService(payUGateway())
    checkoutService.checkout()
# here razorPayApi is not compatible with paymentGateway interface let's fix this using Adapter Pattern


# Good implementation of Adapter Pattern

from abc import ABC, abstractmethod

# Target Interface
# Abstract class to represent a User
class paymentGateway(ABC):
    @abstractmethod
    def makePayment(self):
        pass
class payUGateway(paymentGateway):
    def makePayment(self):
        print("Payment made with PayU")

class razorPayApi:
    def pay(self):
        print("Payment made with Razorpay")

class razorPayAdapter(paymentGateway):
    def __init__(self):
        self.razorPayApi = razorPayApi()
    def makePayment(self):
        self.razorPayApi.pay()  

class checkoutService:    
    def __init__(self, paymentGateway):
        self.paymentGateway = paymentGateway
    def checkout(self):
        self.paymentGateway.makePayment()

if __name__ == "__main__":
    checkoutService = checkoutService(razorPayAdapter())
    checkoutService.checkout()