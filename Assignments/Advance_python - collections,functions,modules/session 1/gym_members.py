'''
1. <p>Create a file named 'gym_members.py' with a list called `members` holding 6 member records for a fictional gym in Ahmedabad. Each record is itself a list of mixed types: name (string), age (integer), city (string), monthly fee in ₹ (number) and active status (True or False). Print one line per member showing every field, reading each field by its index.</p>
2. <p>Extend 'gym_members.py' to update values: raise the fee of every member from Ahmedabad by ₹200, mark one member inactive by changing the last field of their record, and change the city of another member to 'Rajkot'. Print the full list afterwards. Hint: In `members[2][3] = 1500`, the first index picks the record and the second picks the field. Constraint: Change values by index; do not rebuild the list.</p>
3. <p>Add a clean-up step to 'gym_members.py' that removes every inactive member from `members` using `remove()`, then removes the record at index 0 using `pop()` and prints it as 'Removed: ...'. Make at least 2 members inactive before testing. Hint: Removing items while looping over the same list skips elements, so loop over a copy such as `members[:]` or first collect the records to remove.</p>
4. <p>Finish 'gym_members.py' with a while-loop menu (1 Show all, 2 Update fee by name, 3 Remove by name, 4 Exit). Test by updating a member's fee to ₹1,800, removing one member, and removing the unknown name 'Zoya', which must print 'Member not found'. Paste the outputs as a comment at the end of the file. Hint: Loop with `range(len(members))` to find the record whose name matches.</p>

'''
members = [
    ["Amit", 25, "Ahmedabad", 1500, True],
    ["John", 30, "Ahmedabad", 1600, True],
    ["Rachel", 28, "Vadodara", 1400, True],
    ["Divya", 22, "Ahmedabad", 1300, True],
    ["Esha", 35, "Surat", 1700, True],
    ["Farhana", 27, "Ahmedabad", 1550, True]
]

# Display all members 

for member in members:
    print(f"Name: {member[0]}, Age: {member[1]}, City: {member[2]}, Monthly Fee: ₹{member[3]}, Active: {member[4]}")

#2. <p>Extend 'gym_members.py' to update values: raise the fee of every member from Ahmedabad by ₹200, mark one member inactive by changing the last field of their record, and change the city of another member to 'Rajkot'. Print the full list afterwards. Hint: In `members[2][3] = 1500`, the first index picks the record and the second picks the field. Constraint: Change values by index; do not rebuild the list.</p>

# Increase Ahmedabad members' fees
for member in members:
    if member[2] == "Ahmedabad":
        member[3] += 200

# Mark John inactive
members[1][4] = False

# Change Rachel's city to Rajkot
members[2][2] = "Rajkot"

# Display updated members
print("\nUpdated Members:")

for member in members:
    print(member)

#3. <p>Add a clean-up step to 'gym_members.py' that removes every inactive member from `members` using `remove()`, then removes the record at index 0 using `pop()` and prints it as 'Removed: ...'. Make at least 2 members inactive before testing. Hint: Removing items while looping over the same list skips elements, so loop over a copy such as `members[:]` or first collect the records to remove.</p>

# Mark two members inactive
members[1][4] = False 
members[3][4] = False 

# Remove inactive members
for member in members[:]:
    if member[4] == False:
        members.remove(member)

# Remove first member using pop()

removed_member = members.pop(0)

print("\nRemoved:", removed_member)
print("\nRemaining Members:")

for member in members:
    print(member)

# 4. <p>Finish 'gym_members.py' with a while-loop menu (1 Show all, 2 Update fee by name, 3 Remove by name, 4 Exit). Test by updating a member's fee to ₹1,800, removing one member, and removing the unknown name 'Zoya', which must print 'Member not found'. Paste the outputs as a comment at the end of the file. Hint: Loop with `range(len(members))` to find the record whose name matches.</p>


while True:

    print("\n===== GYM MANAGEMENT SYSTEM =====")
    print("1. Show All Members")
    print("2. Update Fee By Name")
    print("3. Remove By Name")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        print("\nAll Gym Members:")

        for member in members:
            print(member)

    elif choice == 2:

        name = input("Enter member name: ")
        found = False

        for i in range(len(members)):

            if members[i][0] == name:

                fee = int(input("Enter new monthly fee: "))

                members[i][3] = fee

                print("Fee updated successfully!")
                found = True
                break

        if found == False:
            print("Member not found")

    elif choice == 3:

        name = input("Enter member name to remove: ")
        found = False

        for i in range(len(members)):

            if members[i][0] == name:

                removed = members.pop(i)

                print("Removed:", removed)

                found = True
                break

        if found == False:
            print("Member not found")

    elif choice == 4:

        print("Thank you for using Gym Management System!")
        break

    else:
        print("Invalid choice! Please try again.")