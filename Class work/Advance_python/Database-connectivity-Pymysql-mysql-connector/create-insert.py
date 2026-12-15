import pymysql

#Connection  with cursor

conn = pymysql.connect(host="localhost",user="root",password="",database="college_db",cursorclass=pymysql.cursors.DictCursor)

# Fetch the existing data 

try:
    with conn.cursor() as cursor:
        sql ="SELECT * FROM students"  #Create table first in shell or cmd and then use the table name here 
        cursor.execute(sql)
        result=cursor.fetchall()
        for row in result:
            print(row)
finally:
    conn.close()

# Insert new data

# try:
#     with conn.cursor() as cursor:
#         sql = "INSERT INTO students(roll_no,name) VALUES (%s,%s)"
#         cursor.execute(sql ,(2,"Misbah"))
#         conn.commit()
# finally:
#     conn.close()



# Insert multiple records for multiple records use cursor.executemany()

# rows = [
#     (3,"Alice"),
#     (4,"Bob")
# ]

# try:

#     with conn.cursor() as cursor:
#         sql = "INSERT INTO students(roll_no,name) VALUES (%s,%s)"
#         cursor.executemany(sql,rows)
#         conn.commit()
# finally:
#     conn.close()

# Update data

