'''
1. <p>Build a nested dictionary named `rooms` in a file named 'pg_room_register.py' for 6 rooms of a fictional PG in Surat. Each key is a room number such as 'R101', and each value is a dictionary with 'occupant' (a name or None), 'rent' (₹4,000 to ₹9,000) and 'sharing' (1, 2 or 3). Loop with `items()` and print one line per room showing the room, the occupant or 'Vacant', and the rent.</p>
2. <p>Extend 'pg_room_register.py' to update values in place: raise the rent of every room with sharing 1 by 10% (rounded to a whole rupee with `round()`), change the occupant of 'R103' to a new name, and set one occupied room's occupant back to None. Print the register before and after the changes. Hint: A nested value needs two keys, like `rooms['R103']['occupant'] = 'Meera'`.</p>
3. <p>Add a 'meals' dictionary inside each room's dictionary in 'pg_room_register.py', with the keys 'breakfast', 'lunch' and 'dinner' set to True or False. Then print a monthly bill line for every occupied room: the rent plus ₹30 a day for breakfast, ₹60 for lunch and ₹60 for dinner, for a 30-day month. Hint: `rooms['R101']['meals']['lunch']` reads three levels deep.</p>
4. <p>Finish 'pg_room_register.py' by asking the user for a room number and printing that room's occupant and monthly bill, or 'Vacant' for a vacant room. Test with a vacant room, an occupied room with all three meals, and 'R999', which must print 'Room not found'. Paste the three outputs as a comment at the end of the file. Hint: Check `if room in rooms:` before reading the key. Constraint: Do not use try/except.</p>

'''

# 1. <p>Build a nested dictionary named `rooms` in a file named 'pg_room_register.py' for 6 rooms of a fictional PG in Surat. Each key is a room number such as 'R101', and each value is a dictionary with 'occupant' (a name or None), 'rent' (₹4,000 to ₹9,000) and 'sharing' (1, 2 or 3). Loop with `items()` and print one line per room showing the room, the occupant or 'Vacant', and the rent.</p>

rooms = {
    "R101": {
        "occupant": "Amit",
        "rent": 6000,
        "sharing": 1
    },

    "R102": {
        "occupant": "Rahul",
        "rent": 4500,
        "sharing": 2
    },

    "R103": {
        "occupant": "Priya",
        "rent": 8000,
        "sharing": 1
    },

    "R104": {
        "occupant": None,
        "rent": 5000,
        "sharing": 2
    },

    "R105": {
        "occupant": "Neha",
        "rent": 7000,
        "sharing": 1
    },

    "R106": {
        "occupant": None,
        "rent": 4000,
        "sharing": 3
    }
}

print("===== PG ROOM REGISTER =====")

for room, details in rooms.items():

    occupant = details["occupant"]

    if occupant == None:
        occupant = "Vacant"

    print(
        "Room:", room,
        "| Occupant:", occupant,
        "| Rent: ₹", details["rent"]
    )

#2. <p>Extend 'pg_room_register.py' to update values in place: raise the rent of every room with sharing 1 by 10% (rounded to a whole rupee with `round()`), change the occupant of 'R103' to a new name, and set one occupied room's occupant back to None. Print the register before and after the changes. Hint: A nested value needs two keys, like `rooms['R103']['occupant'] = 'Meera'`.</p>

print("\n===== BEFORE UPDATES =====")

for room, details in rooms.items():
    print(room, details)


# Increase rent for single-sharing rooms

for room, details in rooms.items():

    if details["sharing"] == 1:

        details["rent"] = round(details["rent"] * 1.10)


# Change R103 occupant

rooms["R103"]["occupant"] = "Meera"


# Make R105 vacant

rooms["R105"]["occupant"] = None


print("\n===== AFTER UPDATES =====")

for room, details in rooms.items():
    print(room, details)

#3. <p>Add a 'meals' dictionary inside each room's dictionary in 'pg_room_register.py', with the keys 'breakfast', 'lunch' and 'dinner' set to True or False. Then print a monthly bill line for every occupied room: the rent plus ₹30 a day for breakfast, ₹60 for lunch and ₹60 for dinner, for a 30-day month. Hint: `rooms['R101']['meals']['lunch']` reads three levels deep.</p>

# Add meals to every room

rooms["R101"]["meals"] = {
    "breakfast": True,
    "lunch": True,
    "dinner": True
}

rooms["R102"]["meals"] = {
    "breakfast": True,
    "lunch": False,
    "dinner": True
}

rooms["R103"]["meals"] = {
    "breakfast": True,
    "lunch": True,
    "dinner": False
}

rooms["R104"]["meals"] = {
    "breakfast": False,
    "lunch": False,
    "dinner": False
}

rooms["R105"]["meals"] = {
    "breakfast": True,
    "lunch": True,
    "dinner": True
}

rooms["R106"]["meals"] = {
    "breakfast": False,
    "lunch": True,
    "dinner": False
}

print("\n===== MONTHLY PG BILLS =====")

for room, details in rooms.items():

    if details["occupant"] != None:

        rent = details["rent"]

        meals = details["meals"]

        daily_meal_cost = 0

        if meals["breakfast"] == True:
            daily_meal_cost += 30

        if meals["lunch"] == True:
            daily_meal_cost += 60

        if meals["dinner"] == True:
            daily_meal_cost += 60

        monthly_meal_cost = daily_meal_cost * 30

        monthly_bill = rent + monthly_meal_cost

        print(
            "Room:", room,
            "| Occupant:", details["occupant"],
            "| Rent: ₹", rent,
            "| Monthly Bill: ₹", monthly_bill
        )

#4. <p>Finish 'pg_room_register.py' by asking the user for a room number and printing that room's occupant and monthly bill, or 'Vacant' for a vacant room. Test with a vacant room, an occupied room with all three meals, and 'R999', which must print 'Room not found'. Paste the three outputs as a comment at the end of the file. Hint: Check `if room in rooms:` before reading the key. Constraint: Do not use try/except.</p>

def calculate_bill(details):

    rent = details["rent"]
    meals = details["meals"]

    daily_meal_cost = 0

    if meals["breakfast"] == True:
        daily_meal_cost += 30

    if meals["lunch"] == True:
        daily_meal_cost += 60

    if meals["dinner"] == True:
        daily_meal_cost += 60

    monthly_bill = rent + (daily_meal_cost * 30)

    return monthly_bill
room = input("\nEnter room number: ")

if room in rooms:

    if rooms[room]["occupant"] == None:

        print("Vacant")

    else:

        occupant = rooms[room]["occupant"]

        monthly_bill = calculate_bill(rooms[room])

        print("Room:", room)
        print("Occupant:", occupant)
        print("Monthly Bill: ₹", monthly_bill)

else:

    print("Room not found")