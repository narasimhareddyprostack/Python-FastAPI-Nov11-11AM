import json 
emp_json_str='''
            {
            "eid":101,
            "ename":"Rahul",
            "avail":true,
            "loc":null
            }
            '''
#convert JSON Str to dict object
emp_dict=json.loads(emp_json_str)
print(emp_dict)