#Extract data from json file
import json 
fp1=open('users.json')
users=json.load(fp1)

print(len(users))
#Traform based on requirement
employees=[]
for user in users:
    employees.append({
        "eid":user['id'],
        "ename":user['name'],
        "loc":user['address']['city']
    })

print(employees)

#Load python data into new json file 
#ie employees.json
fp2=open('employees.json','w')
json.dump(employees,fp2)
print("New JSON File created successfully")