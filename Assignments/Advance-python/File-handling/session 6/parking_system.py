'''
1.
<p>Create a program named 'parking_system.py' with a base class Vehicle (reg_no, owner, hours, rate) and a method parking_charge() returning hours x rate. Add child classes TwoWheeler (₹10 per hour) and FourWheeler (₹30 per hour) that call the parent's __init__ with their own rate. Test with a FourWheeler for 3 hours (₹90) and a TwoWheeler for 5 hours (₹50). Hint: Use super().__init__(...). Constraint: Define parking_charge() only in Vehicle.</p>
2.
<p>Add a class ElectricCar that inherits from FourWheeler in 'parking_system.py', with an extra attribute battery_kwh and a method charging_cost(units) that charges ₹12 per unit. Test with an ElectricCar parked for 2 hours that used 10 units: parking_charge() must give ₹60 and charging_cost(10) must give ₹120.</p>
3.
<p>Add a plain class ValetService with a method valet_fee() returning ₹50, then create ValetElectricCar that inherits from both ElectricCar and ValetService, with a method bill(units) returning parking, charging and valet fees together. Test with 2 hours and 10 units: bill(10) must give ₹230. Hint: ValetService needs no __init__; call ElectricCar.__init__(self, ...) from your child __init__.</p>
4.
<p>Finish 'parking_system.py' with a day-end report: build one list of 8 vehicles that includes at least one object of every class, loop over it, and print the class name, reg_no and parking_charge() for each, then the total parking revenue. Test it, then submit the file. Hint: type(vehicle).__name__ gives the class name. Constraint: Do not use if/elif to check the class of an object.</p>
'''