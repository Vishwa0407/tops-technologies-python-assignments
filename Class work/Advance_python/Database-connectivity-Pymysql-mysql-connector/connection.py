import pymysql
conn = pymysql.connect(
host ="localhost",
user ='root',
password="",
database="college_db"
)

print("connected successfully")
