'''
Docstring for creation-designPatterns.abstractFactory

The Abstract Factory Pattern is a design pattern that provides an interface for creating families of related or dependent objects without 
specifying their concrete classes.
'''


# Bad / violation of Abstract Factory Pattern

# Abstract Factory Interface
from abc import ABC, abstractmethod

class paymentGateway(ABC):
    @abstractmethod
    def makePayment(self):
        pass

class razorPayGateway(paymentGateway):
    def makePayment(self):
        print("Payment made with Razorpay")
class payUGateway(paymentGateway):
    def makePayment(self):
        print("Payment made with PayU")

class Invoice(ABC):
    @abstractmethod
    def generateInvoice(self):
        pass

class IndiaInvoice(Invoice):
    def generateInvoice(self):
        print("India Invoice Generated")

class checkoutService:
    def __init__(self, paymentGateway):
        self.paymentGateway = paymentGateway
        

    def checkout(self):
        if self.paymentGateway == "razorpay":
            self.paymentGateway = razorPayGateway()
        else:
            self.paymentGateway = payUGateway()

        self.paymentGateway.makePayment()
        
        invoice = IndiaInvoice()
        invoice.generateInvoice()
if __name__ == "__main__":
    checkoutService = checkoutService("razorpay")
    checkoutService.checkout()

# Good implementation of Abstract Factory

# Abstract Factory Interface
from abc import ABC, abstractmethod

class paymentGateway(ABC):
    @abstractmethod
    def makePayment(self):
        pass
# Inia Gateway
class razorPayGateway(paymentGateway):
    def makePayment(self):
        print("Payment made with Razorpay")
class payUGateway(paymentGateway):
    def makePayment(self):
        print("Payment made with PayU")

# US Gateway
class stripeGateway(paymentGateway):
    def makePayment(self):
        print("Payment made with Stripe")
class payPalGateway(paymentGateway):
    def makePayment(self):
        print("Payment made with PayPal")



class Invoice(ABC):
    @abstractmethod
    def generateInvoice(self):
        pass

class IndiaInvoice(Invoice):
    def generateInvoice(self):
        print("India Invoice Generated")
class USInvoice(Invoice):
    def generateInvoice(self):
        print("US Invoice Generated")

class regionFactory(ABC):
    @abstractmethod
    def createPaymentGateway(self, paymentGateway):
        pass
    @abstractmethod
    def createInvoice(self):
        pass


class IndiaRegion(regionFactory):
    def createPaymentGateway(self, paymentGateway):
        if paymentGateway == "razorpay":
            return razorPayGateway()
        elif paymentGateway == "payu":
            return payUGateway()
        raise Exception("Invalid Payment Gateway")

    def createInvoice(self):
        return IndiaInvoice()

class USRegion(regionFactory):
    def createPaymentGateway(self, paymentGateway):
        if paymentGateway == "stripe":
            return stripeGateway()
        elif paymentGateway == "paypal":
            return payPalGateway()
        raise Exception("Invalid Payment Gateway")
        
    def createInvoice(self):
        return USInvoice()
    

class checkoutService:
    def __init__(self, regionFactory, paymentGateway):
        self.paymentGateway = regionFactory.createPaymentGateway("razorpay")
        self.invoice = regionFactory.createInvoice()

    def checkout(self):
        self.paymentGateway.makePayment()
        self.invoice.generateInvoice()


if __name__ == "__main__":
    checkoutService = checkoutService(IndiaRegion(), "razorpay")
    checkoutService.checkout()

    checkoutService = checkoutService(USRegion(), "stripe")
    checkoutService.checkout()