'''
invoke below Rest API and write user data into MYSQL DB - employees table
API URL:
Method Type:GET

MYSQL host=localhost
MYSQL Database and Table: dbthree,employees
'''
#Extract
import requests,mysql.connector
user_resp=requests.get('https://jsonplaceholder.typicode.com/users')
users=user_resp.json() 
#Tranform
sql_data=[]
for user in users:
    sql_data.append((user['id'],user['name'],45000.45,user['address']['city']))
#Load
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
    cursor.executemany(sql_st,sql_data)
    dbcon.commit()
    print("Table - more row's are inserted Successfully")

except Exception as err:
    print(err)

finally:
    if cursor is not None:
        cursor.close()
    if dbcon is not None:
        dbcon.close()