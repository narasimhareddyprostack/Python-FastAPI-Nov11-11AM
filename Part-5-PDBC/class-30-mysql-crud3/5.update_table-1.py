import mysql.connector
dbcon=None 
cursor=None
try:
    dbcon=mysql.connector.connect(host='localhost',user='root',password='root',database='dbfour')
    cursor=dbcon.cursor()
   
    sql_st='''  update employees
                set ename="Rahul Gandhi"
                where eid=101; 
                 ''' 
    
    cursor.execute(sql_st)
    dbcon.commit()
    print("Data Updated Succesfully")
        

except Exception as err:
    print(err)
finally:
    if cursor is not None:
        cursor.close()
    if dbcon is not None:
        dbcon.close()