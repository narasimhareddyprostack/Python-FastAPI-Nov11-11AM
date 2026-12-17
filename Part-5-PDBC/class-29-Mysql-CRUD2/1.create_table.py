import mysql.connector
dbcon=None 
cursor=None
try:
    dbcon=mysql.connector.connect(host='localhost',
                                  user='root',
                                  password='root',
                                  database='dbthree')
    cursor=dbcon.cursor()
    sql_st='''
            CREATE TABLE EMPLOYEES(
            EID INT,
            ENAME VARCHAR(32),
            ESAL FLOAT,
            LOC VARCHAR(32)
            );
            '''
    cursor.execute(sql_st)
    print("New Table Created Successfully")
except Exception as err:
    print(err)

finally:
    if cursor is not None:
        cursor.close()
    if dbcon is not None:
        dbcon.close()