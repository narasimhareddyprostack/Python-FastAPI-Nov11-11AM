import mysql.connector
dbcon=None 
cursor=None
try:
    dbcon=mysql.connector.connect(host='localhost',user='root',password='root',database='dbfour')
    cursor=dbcon.cursor()
    eid=int(input("Enter Employee Id:"))
    ename=input("Enter New Name:")
    sql_st='''  update employees
                set ename=%s
                where eid=%s; 
                 ''' 
    
    cursor.execute(sql_st,(ename,eid))
    dbcon.commit()
    print("Data Updated Succesfully")
        

except Exception as err:
    print(err)
finally:
    if cursor is not None:
        cursor.close()
    if dbcon is not None:
        dbcon.close()