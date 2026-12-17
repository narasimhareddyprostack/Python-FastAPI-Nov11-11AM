from pymongo import MongoClient
from pymongo.errors import DuplicateKeyError,PyMongoError
try:
    client=MongoClient('mongodb://localhost:27017/') 
    db=client['dbone']
    emp_col=db['employees']

    emp_col.insert_one({"eid":101,"ename":"RG"})
    
    print("Document Inserted succesfully")
except PyMongoError as err:
    print(err)