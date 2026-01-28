'''
As per OCP, Software entities (classes, modules, functions, etc.) 
should be open for extension, but closed for modification.
'''

from abc import ABC , abstractmethod


class TaxCalculator(ABC):
    @abstractmethod
    def calculate_tax(self, amount):
        pass
        
class IndiaTaxCalculator(TaxCalculator):
    def calculate_tax(self, amount):
        return amount * 0.18
        
class USATaxCalculator(TaxCalculator):
    def calculate_tax(self, amount):
        return amount * 0.25
    
class invoice :
    def __init__(self, amount, tax_calculator):
        self.amount = amount
        self.tax_calculator = tax_calculator
        
    def calculate_tax(self):
        return self.tax_calculator.calculate_tax(self.amount)

amount = 100
tax_calculator = IndiaTaxCalculator()
invoice = invoice(amount, tax_calculator)
print(invoice.calculate_tax())

tax_calculator = USATaxCalculator()
invoice = invoice(amount, tax_calculator)
print(invoice.calculate_tax())