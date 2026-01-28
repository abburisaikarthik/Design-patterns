'''
Docstring for SOLID.interfaceSegregationPrinciple
It says: "Don't force a class to depend on methods it does not use."
'''
# Bad / violation of ISP
from abc import ABC, abstractmethod

# Abstract Base Class in Python
class UberUser(ABC):

    @abstractmethod
    def bookRide(self):
        pass

    @abstractmethod
    def acceptRide(self):
        pass

    @abstractmethod
    def trackEarnings(self):
        pass

    @abstractmethod
    def ratePassenger(self):
        pass

    @abstractmethod
    def rateDriver(self):
        pass

'''
Here in the above class, we are forced to implement all the methods if we want to use the class.
'''

# Good implementation of ISP
from abc import ABC, abstractmethod

class RiderInterface(ABC):
    @abstractmethod
    def book_ride(self):
        pass

    @abstractmethod
    def rate_driver(self):
        pass

class DriverInterface(ABC):
    @abstractmethod
    def accept_ride(self):
        pass

    @abstractmethod
    def track_earnings(self):
        pass

    @abstractmethod
    def rate_passenger(self):
        pass

'''
Here in the above class, we are not forced to implement all the methods if we want to use the class.'''