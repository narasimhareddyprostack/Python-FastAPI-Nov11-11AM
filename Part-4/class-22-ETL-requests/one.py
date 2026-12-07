#invoke rest api and print all user names
'''
Rest API -1
-----------
usage: fetch all users
API URL:https://jsonplaceholder.typicode.com/users
Method Type:GET
Required Fields:None
Access Type:Public
'''
import requests
user_resp=requests.get('https://jsonplaceholder.typicode.com/users')
status_code=user_resp.status_code
print(status_code)

users=user_resp.json()
print(len(users))

for user in users:
    print(user['username'])