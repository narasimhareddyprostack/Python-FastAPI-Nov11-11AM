#Invoke Below Rest API 
#and write user data in mongodb database collection(uid,uname,city)
'''
Usage:fetch users
API URL:https://jsonplaceholder.typicode.com/users
Method Type:GET
Required Fields: None
'''


#Extract data from - Rest API
import requests 
user_resp=requests.get('https://jsonplaceholder.typicode.com/users')
users=user_resp.json()

status_code=user_resp.status_code
print(len(users))
print(type(users))
print(status_code)