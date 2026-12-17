import mysql.connector
dbcon=None 
cursor=None
try:
    dbcon=mysql.connector.connect(host='localhost',user='root',password='root',database='dbfour')
    cursor=dbcon.cursor()
    sql_st='''  SELECT * from employees; ''' 
    cursor.execute(sql_st)
    employees=cursor.fetchall()
    print(employees)
    for emp in employees:
        print(emp[1],"- Salary:",emp[2])
        

except Exception as err:
    print(err)
finally:
    if cursor is not None:
        cursor.close()
    if dbcon is not None:
        dbcon.close()