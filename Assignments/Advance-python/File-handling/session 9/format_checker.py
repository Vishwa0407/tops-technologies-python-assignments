'''
1.
<p>Write a program named 'format_checker.py' with a function is_valid_pin(text) that uses re.match() to accept only 6-digit Indian PIN codes whose first digit is not 0. Test it with 380015 and 110001 (valid) and 056001, 38001, 3800155 and 38O015 with the letter O (invalid). Hint: re.match() only checks the start of the text, so end the pattern with $ or 3800155 will wrongly pass.</p>
2.
<p>Add a function find_mobile(text) to 'format_checker.py' that uses re.search() to return the first Indian mobile number found inside a sentence, or None. A mobile number is 10 digits starting with 6 to 9, optionally preceded by +91. Test with 'Call 9000012345 after 6 pm', 'Reach me on +919000012345', 'Flat 5000012345' and 'Ring 900001234'. Constraint: Use only obviously fake numbers.</p>
3.
<p>Add a function to 'format_checker.py' that reads 'addresses.txt' (create it with 8 invented address lines, each containing a 6-digit PIN, and 3 of them also an invented mobile number), uses re.findall() to collect all PIN codes and prints each distinct PIN with how many times it appears using a dictionary. Hint: If your pattern has a group, findall() returns the group contents; use (?:...) for non-capturing groups and \b around the PIN so mobile numbers are not matched.</p>
4.
<p>Finish the program as 'contact_cleaner.py' that imports your functions from 'format_checker.py' and reads 'contacts.txt' (12 lines in the format Name,Mobile,PIN, with at least 4 deliberately wrong lines covering a bad mobile, a bad PIN and both), and writes 'valid_contacts.txt' and 'rejected_contacts.txt' with a reason on each rejected line. Submit the folder 'contact_cleaner' with all files. Hint: Treat a mobile as valid when find_mobile(field) returns the whole field unchanged.</p>

'''