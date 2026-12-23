
# tuition_fee_book.py

students = [
    "Amit", "Rahul", "Priya", "Neha",
    "Karan", "Riya", "Vishal", "Meera"
]

fees = [1200, 1500, 1800, 1000, 2000, 1600, 2200, 1400]


# Task 1: Convert lists into dictionary using zip()

fee_book = dict(zip(students, fees))

print("===== TUITION FEE BOOK =====")

for name, fee in fee_book.items():
    print(name, ": ₹", fee)


# Task 2: Create paid_status using range()

status = [
    "Paid", "Pending", "Paid", "Pending",
    "Paid", "Pending", "Paid", "Pending"
]

paid_status = {}

for i in range(len(students)):
    paid_status[students[i]] = status[i]

print("\n===== PENDING STUDENTS =====")

for name, payment_status in paid_status.items():

    if payment_status == "Pending":
        print(name)


# Task 3: Create nested dictionary

ledger = {}

for name, fee in fee_book.items():

    ledger[name] = {
        "fee": fee,
        "status": paid_status[name]
    }

print("\n===== STUDENT LEDGER =====")

for name, details in ledger.items():
    print(name, ":", details)


# Calculate pending amount and paid students

pending_amount = 0
paid_students = 0

for name, details in ledger.items():

    if details["status"] == "Pending":
        pending_amount += details["fee"]

    elif details["status"] == "Paid":
        paid_students += 1

print("\nTotal Pending Amount: ₹", pending_amount)
print("Number of Paid Students:", paid_students)


# Task 4: Create reusable function

def lists_to_dict(keys, values):

    if len(keys) != len(values):

        print("Lists differ in length")
        return {}

    result = {}

    for i in range(len(keys)):
        result[keys[i]] = values[i]

    return result


# Test with 8 names and 8 fees

print("\n===== TEST 1 =====")

fee_book = lists_to_dict(students, fees)

print(fee_book)


# Use the function-created dictionary for ledger

ledger = {}

for name, fee in fee_book.items():

    ledger[name] = {
        "fee": fee,
        "status": paid_status[name]
    }


# Test with 8 names and 7 fees

print("\n===== TEST 2 =====")

short_fees = [1200, 1500, 1800, 1000, 2000, 1600, 2200]

result = lists_to_dict(students, short_fees)

print(result)

