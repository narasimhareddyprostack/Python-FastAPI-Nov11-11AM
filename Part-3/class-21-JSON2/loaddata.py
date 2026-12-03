import json 
movie_data=[
    {'mid':1,'name':'Jailer1','avail':True,'discount':None},
    {'mid':2,'name':'Jailer2','avail':True,'discount':None},
    {'mid':3,'name':'Jailer3','avail':False,'discount':None},
    {'mid':4,'name':'Jailer4','avail':False,'discount':None},
    {'mid':5,'name':'Jailer5','avail':False,'discount':None},
]
#write movies data into new json file
fp=open('movies.json','w')
json.dump(movie_data,fp)
print("New File Created succesfully")