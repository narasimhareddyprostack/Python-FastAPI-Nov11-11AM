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
           INSERT INTO EMPLOYEES
           VALUES
           (101,'Rahul',45000.45,'Bangalore');
            '''
    cursor.execute(sql_st)
    dbcon.commit()
    print("Table - one row inserted Successfully")

except Exception as err:
    print(err)

finally:
    if cursor is not None:
        cursor.close()
    if dbcon is not None:
        dbcon.close()