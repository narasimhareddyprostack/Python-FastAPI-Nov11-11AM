'''
Rest API -1
-----------
usage: fetch all users
API URL:https://jsonplaceholder.typicode.com/users
Method Type:GET
Required Fields:None
Access Type:Public
'''
#write a python script to invoke Rest API  
#and Load user data(uid,username,city,company) into 
#a)New json file - users.json
#b)New csv file - usres.csv

#Extract Data from Rest API
import requests,json,csv 
fp1=open('users.json','w')
fp2=open('users.csv','w')
user_resp=requests.get('https://jsonplaceholder.typicode.com/users')
users=user_resp.json()

#Transform - according to json,csv file
users_json=[]
users_csv=[]
for user in users:
    users_json.append({"uid":user['id'],
                       "username":user['name'],
                       "city":user['address']['city'],
                       "compary":user['company']['name']
                       
                       })

print(users_json)

#Load
json.dump(users_json,fp1)
print("Happy Weekend!")