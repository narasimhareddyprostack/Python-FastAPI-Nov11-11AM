import mysql.connector
dbcon=None
cursor=None 
try:
    dbcon=mysql.connector.connect(host='localhost',
                                  user='root',
                                  password='root',
                                  database='dbtwo')
    cursor=dbcon.cursor() # To execute SQL St 
    sql_st=''' 
            CREATE TABLE EMPLOYEES(
            eid int, 
            ename varchar(32),
            esal float,
            loc varchar(32)
            );
             '''
    cursor.execute(sql_st)
    print("New Table Created succesffully") 
except Exception as err:
    print(err)
finally:
    pass 