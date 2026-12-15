'''
1.
<p>Write a program named 'pg_allotment.py' with a dictionary of 6 rooms (R101 to R106, each with capacity 2 or 3) and a dictionary that keeps the list of students in each room. Add a function allot(student_name, room_no) that adds the student and returns a confirmation message. Test it from code with 4 invented students for 2 different rooms.</p>
2.
<p>Add three user-defined exceptions to 'pg_allotment.py', InvalidRoomError, RoomFullError and DuplicateStudentError, each created as `class Name(Exception)` with `pass`. Make allot() use the raise keyword with a clear message for a room that does not exist, a room already at capacity and a student who already has a room. Constraint: Write only the class line and pass; no __init__ or other methods, as classes come later.</p>
3.
<p>Add a menu loop to 'pg_allotment.py' that asks for a student name and room number and calls allot(), catching each of the three custom exceptions in its own except block and printing its message. Test with these 6 entries: 2 valid, 1 unknown room, 1 full room (fill a 2-bed room first), 1 duplicate student and 1 more valid.</p>
4.
<p>Add a function vacate(student_name) to 'pg_allotment.py' that removes the student from their room using remove(). First call it with a name never allotted so Python shows a traceback, and paste that traceback into ChatGPT (free version) to ask what its last line means. Then add StudentNotFoundError, raise it from vacate() and handle it in the menu. Constraint: Use ChatGPT only to understand the traceback; write the fix yourself.</p>
'''