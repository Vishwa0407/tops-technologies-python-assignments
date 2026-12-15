'''
1.
<p>Write a program named 'log_viewer.py' that reads 'issue_log.txt' and prints each line with its line number using readline() in a while loop. Create the log yourself with 10 lines in the format B01,Monsoon Mathematics,Meera Joshi,2026-08-03 (invented books and members). Hint: readline() returns an empty string '' only at the end of the file. Constraint: Do not use read(), readlines() or a for loop on the file.</p>
2.
<p>Extend 'log_viewer.py' to call tell() before reading each line and save (line_number, position) tuples in a list named line_index, then print the list at the end. Hint: tell() raises an error while you loop with `for line in file`, so keep using readline().</p>
3.
<p>Add a lookup to 'log_viewer.py' that asks for a line number and uses seek() with the saved position from line_index to jump straight to that line and print it. Test with lines 1, 7, 10 and 25; line 25 must print the message 'No such line' instead of crashing. Constraint: Do not read the file again from the top to find the line.</p>
4.
<p>Finish 'log_viewer.py' as a menu loop with A show all, J jump to a line, R show the last 3 entries and Q quit. Option R must seek to the saved position of the third-last line and read to the end. Test with your 10-line log and a 2-line log, then submit the folder 'library_log_viewer' with both log files. Hint: line_index[-3:] works even when the list has fewer than 3 items.</p>
'''