'''
1.
<p>Write a program named 'society_register.py' that asks for a flat number, owner name, month and maintenance amount in ₹, then appends one line such as A-101|Rohan Desai|Aug|1800 to 'payments.txt' using file mode 'a'. Enter 6 payments for invented flats across two different months. Hint: write() does not add a new line by itself, so end each line with \n, and call close() or the last lines may not be saved. Constraint: Use open() and close() only; do not use try/except.</p>
2.
<p>Extend 'society_register.py' to read 'payments.txt' once with read() and print every payment as an aligned table with the columns Flat, Owner, Month and Amount (₹), followed by the total collected. Hint: text.split("\n") gives the lines (the last item may be empty), then line.split("|") gives the fields; convert the amount with int() before adding.</p>
3.
<p>Add a function write_summary() to 'society_register.py' that creates 'summary.txt' in file mode 'w' with one line per month, such as Aug: ₹5400, using a dictionary of month-wise totals. Constraint: Calling the function twice must leave exactly one summary in the file, not two copies.</p>
4.
<p>Finish 'society_register.py' as a menu loop with the options 1 Add payment, 2 View all, 3 Write summary and 4 Exit, repeating until 4 is chosen. Test it by adding 2 more payments, viewing, writing the summary and exiting. Submit the folder 'society_register' holding the .py file, 'payments.txt' and 'summary.txt'. Hint: Move your add and view code into functions first, then call them from the menu.</p>
'''