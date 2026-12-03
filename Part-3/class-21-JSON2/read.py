import json 
fp=open('users.json','r')
users=json.load(fp)

print(type(users))
print(users)
