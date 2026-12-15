'''
1.
<p>Create a program named 'gym_manager.py' with a class Member whose __init__ takes name, plan and months and stores them as attributes, and also stores the fee per month from a dictionary: Basic ₹800, Standard ₹1200, Premium ₹1800. Create 5 Member objects for invented members and print each one's name, plan and monthly fee. Constraint: Use only a class with __init__ and plain methods; no inheritance.</p>
2.
<p>Add two methods to the Member class in 'gym_manager.py': total_fee(), which returns fee per month x months, and renew(extra_months), which adds to the member's months. Test with a Standard member for 3 months (total ₹3600), then renew(2) and print the new total (₹6000). Hint: Methods take self as the first parameter, and renew() must change self.months.</p>
3.
<p>Add a menu loop to 'gym_manager.py' with 1 Add member, 2 Show all and 3 Exit. Option 1 asks for name, plan and months (1 to 12), rejects a wrong plan or months with a message, creates a Member object and appends it to a list named members. Option 2 prints every member and the total revenue. Test by adding 4 members.</p>
4.
<p>Finish 'gym_manager.py' by adding menu option 4 Renew membership, which asks for a member's name, finds that Member object in the members list, calls renew() and prints the new total fee. An unknown name must print 'Member not found'. Test by adding 3 members and renewing one by 2 months, then submit the file 'gym_manager.py'.</p>
'''