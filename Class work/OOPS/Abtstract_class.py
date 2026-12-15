"""

An abstract class in Python is a blueprint class that cannot be instantiated on its own 
and requires subclasses to implement specific methods. You create one 
using Python's built-in ( abc ) module by inheriting from ABC and decorating methods 
with @abstractmethod

from abc import ABC, abstractmethod

class Animal(ABC):
    
    @abstractmethod
    def sound(self):
        pass 

# animal = Animal()  # Raises: TypeError  we can not declare abtract class object

"""


from abc import ABC, abstractmethod

class Animal(ABC):
    
    @abstractmethod
    def sound(self):
        pass 
    
    def walk(self):
        pass 

# animal = Animal()  # Raises: TypeError  we can not declare abtract class object

class Dog(Animal):
    def sound(self):
        return "Bark"

dog = Dog()
print(dog.sound())

#Example 2

from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self,amount):
        pass
class UpiPayment(Payment):
    def pay(self,amount):
        print("Paid Rs.",amount,"using UPI")
class CardPayment(Payment):
    def pay(self,amount):
        print("Paid Rs.",amount, "using Credit card")
