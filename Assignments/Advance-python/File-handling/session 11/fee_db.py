''''
1.
<p>Write a program named 'fee_db.py' that uses pymysql (or the MySQL connector used in class) to create a database 'tuition_fee_db' if missing and a table students (id as an auto-increment primary key, name, class_name, monthly_fee) with CREATE TABLE IF NOT EXISTS, then print 'Table ready'. Hint: Connect once without the database argument to run CREATE DATABASE IF NOT EXISTS, then connect again with database='tuition_fee_db'.</p>
2.
<p>Add a function add_student(name, class_name, monthly_fee) to 'fee_db.py' that inserts a row using a parameterised INSERT with %s placeholders, and a menu loop with 1 Add student and 0 Exit. Add 6 invented students in classes such as 'Class 8' (monthly fee between ₹500 and ₹2000). Hint: Without conn.commit() the rows will not be saved. Constraint: Do not build the SQL with f-strings, + or format().</p>
3.
<p>Add menu options 2 View all students and 3 Search by class to 'fee_db.py' using SELECT and fetchall(), printing the rows in aligned columns. Search must use a %s placeholder; test it with an existing class and a class that has no students, which must print 'No students found'. Hint: A single parameter is passed as a one-item tuple, for example (class_name,).</p>
4.
<p>Finish 'fee_db.py' by adding option 4 Update fee, which changes a student's monthly_fee by id, and option 5 Delete student, which removes a row by id. Use parameterised queries and commit(), and print 'No such student' when cursor.rowcount is 0. Test by updating one fee, deleting one student and using an id that does not exist, then submit the folder 'tuition_fee_tracker'.</p>

'''