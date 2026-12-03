#Extract data from json file
import json 
fp1=open('users.json')
users=json.load(fp1)

print(len(users))