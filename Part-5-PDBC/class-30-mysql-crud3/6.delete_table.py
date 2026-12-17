import mysql.connector
dbcon=None 
cursor=None
try:
    dbcon=mysql.connector.connect(host='localhost',user='root',password='root',database='dbfour')
    cursor=dbcon.cursor()
    
    eid=int(input("Enter Employee id:"))
    sql_st='''  delete from employees
                where eid=%s;
                 ''' 
    
    cursor.execute(sql_st,[eid])
    dbcon.commit()
    print("Deleted all rows Succesfully")
        

except Exception as err:
    print(err)
finally:
    if cursor is not None:
        cursor.close()
    if dbcon is not None:
        dbcon.close()