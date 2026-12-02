import json 
emp={'eid': 101, 
     'ename': 'Rahul', 
     'avail': True, 
     'loc': None
    }
#convert python object 2 json str
emp_json_str=json.dumps(emp)
print(emp_json_str)