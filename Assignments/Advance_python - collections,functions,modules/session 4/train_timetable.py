'''
1. <p>Create a file named 'train_timetable.py' with a tuple `routes` holding 6 route tuples. Each route is a mixed tuple: train name (a fictional name), from city, to city, departure time as an 'HH:MM' string, distance in km (integer) and AC available (True or False). Use real Indian cities. Print each route as one readable line.</p>
2. <p>Extend 'train_timetable.py' to use slicing. For every route, print the two cities with `route[1:3]` and the last two fields with `route[-2:]`. Then print the first three routes with `routes[:3]` and every second route with a step of 2. Hint: The end index of a slice is excluded, so `route[1:3]` stops before index 3.</p>
3. <p>Write a function `reschedule(routes, index, new_time)` in 'train_timetable.py' that returns a new `routes` tuple in which only the route at that index has the new departure time. If the index is not valid, print 'Invalid route number' and return `routes` unchanged. Print the old and new tuples to show the change. Constraint: Do not assign to a tuple; convert with `list()` and back with `tuple()`.</p>
4. <p>Finish 'train_timetable.py' with a function `fare(route)` that returns the fare rounded to 2 decimals: distance x ₹1.20 for non-AC and distance x ₹2.10 for AC. Print a fare table with train name, from city, to city and fare for all 6 routes. Test `reschedule` with index 2 and index 8 and paste all outputs as a comment at the end of the file.</p>

'''
#1. <p>Create a file named 'train_timetable.py' with a tuple `routes` holding 6 route tuples. Each route is a mixed tuple: train name (a fictional name), from city, to city, departure time as an 'HH:MM' string, distance in km (integer) and AC available (True or False). Use real Indian cities. Print each route as one readable line.</p>

# train_timetable.py

routes = (
    ("Sabarmati Express", "Ahmedabad", "Mumbai", "06:30", 530, True),
    ("Girnar Superfast", "Ahmedabad", "Jaipur", "08:15", 680, False),
    ("Gujarat Mail", "Mumbai", "Ahmedabad", "21:00", 490, True),
    ("Saurashtra Express", "Rajkot", "Surat", "07:45", 420, False),
    ("Ganga Express", "Ahmedabad", "Delhi", "18:30", 950, True),
    ("Deccan Queen", "Mumbai", "Pune", "17:10", 190, False)
)

print("===== TRAIN TIMETABLE =====")

for route in routes:

    print(
        "Train:", route[0],
        "| From:", route[1],
        "| To:", route[2],
        "| Departure:", route[3],
        "| Distance:", route[4], "KM",
        "| AC:", route[5]
    )

# 2. <p>Extend 'train_timetable.py' to use slicing. For every route, print the two cities with `route[1:3]` and the last two fields with `route[-2:]`. Then print the first three routes with `routes[:3]` and every second route with a step of 2. Hint: The end index of a slice is excluded, so `route[1:3]` stops before index 3.</p>

print("\n===== ROUTE CITIES =====")

for route in routes:

    print(route[1:3])

print("\n===== DISTANCE AND AC =====")

for route in routes:

    print(route[-2:])

print("\n===== FIRST THREE ROUTES =====")

print(routes[:3])

print("\n===== EVERY SECOND ROUTE =====")

print(routes[::2])

#3. <p>Write a function `reschedule(routes, index, new_time)` in 'train_timetable.py' that returns a new `routes` tuple in which only the route at that index has the new departure time. If the index is not valid, print 'Invalid route number' and return `routes` unchanged. Print the old and new tuples to show the change. Constraint: Do not assign to a tuple; convert with `list()` and back with `tuple()`.</p>

def reschedule(routes, index, new_time):

    if index < 0 or index >= len(routes):

        print("Invalid route number")
        return routes

    # Convert outer tuple into list
    new_routes = list(routes)

    # Convert selected route into list
    selected_route = list(new_routes[index])

    # Update departure time
    selected_route[3] = new_time

    # Convert route back into tuple
    new_routes[index] = tuple(selected_route)

    # Convert complete list back into tuple
    return tuple(new_routes)


# Test reschedule function

print("\n===== RESCHEDULE TRAIN =====")

old_routes = routes

new_routes = reschedule(routes, 2, "22:30")

print("Old Routes:")
print(old_routes)

print("\nNew Routes:")
print(new_routes)


# Test invalid index

invalid_routes = reschedule(routes, 8, "10:30")

#4. <p>Finish 'train_timetable.py' with a function `fare(route)` that returns the fare rounded to 2 decimals: distance x ₹1.20 for non-AC and distance x ₹2.10 for AC. Print a fare table with train name, from city, to city and fare for all 6 routes. Test `reschedule` with index 2 and index 8 and paste all outputs as a comment at the end of the file.</p>

def fare(route):

    distance = route[4]
    ac_available = route[5]

    if ac_available == True:

        total_fare = distance * 2.10

    else:

        total_fare = distance * 1.20

    return round(total_fare, 2)


# Display fare table

print("\n===== TRAIN FARE TABLE =====")

print("Train Name | From | To | Fare")

for route in new_routes:

    train_name = route[0]
    from_city = route[1]
    to_city = route[2]

    total_fare = fare(route)

    print(train_name, "|", from_city, "|",
          to_city, "| ₹", total_fare)