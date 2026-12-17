from pymongo import MongoClient
from pymongo.errors import DuplicateKeyError,PyMongoError
employees=[
    {'eid':102,'ename':'SG','gender':'Female'},
    {'eid':103,'ename':'PG','gender':'Female'},
    {'eid':104,'ename':'Alia','gender':'Female'},
    {'eid':105,'ename':'Rajini','gender':'Male'},
    {'eid':106,'ename':'RK','gender':'Male'},
    {'eid':107,'ename':'Ravi','gender':'Male'},
    {'eid':108,'ename':'Nishanth','gender':'Male'},
    {'eid':109,'ename':'Saketh','gender':'Male'}
]
try:
    client=MongoClient('mongodb://localhost:27017/') 
    db=client['dbone']
    emp_col=db['employees']

    emp_col.insert_many(employees)
    
    print("Document's Inserted succesfully")
except PyMongoError as err:
    print(err)