"""
Python Encapsulation

Encapsulation is about protecting data inside a class.
It means keeping data (properties) and methods together in a class, 
while controlling how the data can be accessed from outside the class.

This prevents accidental changes to your data and hides the internal details 
of how your class works.


Private Properties
In Python, you can make properties private by using a double underscore 

__ prefix:  example : __age  : now we can't access out of class 

"""


#Create a private class property named __age:

class Person:
  def __init__(self, name, age):
    self.name = name
    self.__age = age # Private property

p1 = Person("Emil", 25)
print(p1.name)
# print(p1.__age) # This will cause an error

# Note: Private properties cannot be accessed directly from outside the class.


class Employee:
  def __init__(self):
    self.name = "Asha"      #public
    self._department="QA"   # Protected style
    self.__salary= 45000    # private style 

  def set_salary(self,salary):
    self.__salary = salary
  def get_salary(self):
    return self.__salary

emp = Employee()
print(emp.name)
print(emp._department)
emp.set_salary(50000)
print(emp.get_salary())


# Get Private Property Value
#Use a getter method to access a private property:

class Person:
  def __init__(self, name, age):
    self.name = name
    self.__age = age

  def get_age(self):
    return self.__age

p1 = Person("Tobias", 25)
print(p1.name)
print(p1.get_age())
# print(p1.__age) # we can't access protected variable out of class


# using @property

class Employee:
  def __init__(self,salary):
    self.__salary = salary
  @property
  def salary(self):
    return self.__salary
  @salary.setter
  def salary(self,new_salary):
    if new_salary > 0:
      self.__salary = new_salary
    else:
      raise ValueError("Salary must be positive")

emp = Employee(400000)
print(emp.salary)
emp.salary=500000
print(emp.salary)
