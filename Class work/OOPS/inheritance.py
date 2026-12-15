# """
# Python Inheritance

# Inheritance allows us to define a class that inherits 
# all the methods and properties from another class.

# Parent class is the class being inherited from, also called base class.

# Child class is the class that inherits from another class, 
# also called derived class.

# There are 5 types of Inheritance 

# 1) Single Level 
# 2) Multilevel Level 
# 3) Multiple
# 4) Hierarchical
# 5) Hybrid

# """

# class Person:
#   def __init__(self, fname, lname):
#     self.firstname = fname
#     self.lastname = lname

#   def printname(self):
#     print(self.firstname, self.lastname)

# class Student(Person):
#   pass

# x = Student("Mike", "Olsen")
# x.printname()


# """
# Add the __init__() function to the Student class:
# When you add the __init__() function, the child class will 
# no longer inherit the parent's __init__() function.
# """

# # Example 2

# class Calculator:
#   def add(self,a,b):
#     return a + b
#   def subtract(self,a,b):
#     return a - b
# class ScientificCalculator(Calculator):
    
#     def power(self,a,b):
#       return a ** b

# sci_calc = ScientificCalculator()
# print(sci_calc.add(5,3))
# print(sci_calc.subtract(5,3))
# print(sci_calc.power(5,3))
  
"""
Python Inheritance

Inheritance allows us to define a class that inherits 
all the methods and properties from another class.

Parent class is the class being inherited from, also called base class.

Child class is the class that inherits from another class, 
also called derived class.

There are 5 types of Inheritance

  1) Single Level,
  2) Multilevel Level
  3) Multiple 
  4) Hierarchical 
  5) Hybride


"""

# class Person:
#   def __init__(self, fname, lname):
#     self.firstname = fname
#     self.lastname = lname

#   def printname(self):
#     print(self.firstname, self.lastname)

# class Student(Person):
#   pass

# x = Student("Mike", "Olsen")
# x.printname()


'''
Add the __init__() function to the Student class:
When you add the __init__() function, the child class will 
no longer inherit the parent's __init__() function.

'''

class Person:
  def __init__(self, a, b):
    self.a = a
    self.b = b

  def sum(self):
    print(self.a + self.b)
    

class Student(Person):
  
  def __init__(self,a,b,c):
  
    super().__init__(a,b)
    self.c = c  # New child attribute
  
  def multi(self):
    print(self.a * self.b * self.c)
    

x = Student(10,5,3)
x.sum()
x.multi()

# example 2 
class Calculator:
  def add(self,a,b):
    return a + b
  def subtract(self,a,b):
    return a - b
class ScientificCalculator(Calculator):
    
    def power(self,a,b):
      return a ** b

sci_calc = ScientificCalculator()
print(sci_calc.add(5,3))
print(sci_calc.subtract(5,3))
print(sci_calc.power(5,3))