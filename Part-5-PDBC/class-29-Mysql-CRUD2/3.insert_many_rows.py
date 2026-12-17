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
           INSERT INTO EMPLOYEES(EID,ENAME,ESAL,LOC)
           VALUES
           (%s,%s,%s,%s);
            '''
    sql_data=[(102,'SG',55000.55,'Chennai'),
              (103,'PG',55000.55,'Chennai'),
              (104,'Modi',65000.55,'ND'),
              (105,'Amith',75000.55,'ND'),
              (106,'Ranji',85000.55,'Chennai'),
              (107,'VS',95000.55,'Bangalore')
              ]
    cursor.executemany(sql_st,sql_data)
    dbcon.commit()
    print("Table - more row's inserted Successfully")

except Exception as err:
    print(err)

finally:
    if cursor is not None:
        cursor.close()
    if dbcon is not None:
        dbcon.close()