'''
1.
<p>Write a program named 'emi_calculator.py' with a function calculate_emi(principal, annual_rate, months) using EMI = P x r x (1+r)^n / ((1+r)^n - 1), where r = annual_rate / 12 / 100. Ask for the three values and print the EMI, total payable and total interest to 2 decimals. Test with ₹5,00,000 at 9.5% for 60 months; the EMI is about ₹10,500.93.</p>
2.
<p>Make the inputs in 'emi_calculator.py' safe: wrap the conversions in try/except ValueError inside a while loop that prints a clear message and asks again until all three values are valid numbers. Test with 'five lakh', '9.5.5' and then valid values. Hint: float('abc') raises ValueError. Constraint: Do not use a bare except; always name the exception class.</p>
3.
<p>Add a batch mode to 'emi_calculator.py' that reads 'loan_requests.txt', which you create with 6 lines in the format Kiran Patel,250000,10.5,36. Include one line with 0 as the rate, one with the text 'sixty' as months and one with a missing field. Print the EMI or a one-line reason for each line using separate except blocks for ValueError, ZeroDivisionError and IndexError. Hint: With a rate of 0, (1+r)**n - 1 becomes 0.</p>
4.
<p>Finish 'emi_calculator.py' so the batch mode asks for the file name, catches FileNotFoundError with a clear message and then asks again, and writes every result line to 'emi_report.txt'. Test with a wrong name first, then 'loan_requests.txt'. Submit the folder 'emi_calculator' with both files. Constraint: Do not use finally or else.</p>
'''