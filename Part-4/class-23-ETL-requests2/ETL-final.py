#Extract data from API
import requests,json
product_resp=requests.get('https://dummyjson.com/products')
products=product_resp.json()['products']

#Tranform according to json,csv 
#beauty_products=[data loop condition]
#beauty_products=[data - for prod in products - condition]
#beauty_products=[data   for prod in products if prod['category']=="beauty"]
beauty_products=[{"pid":prod['id'],"pname":prod['title']}  for prod in products if prod['category']=="beauty"]
print(beauty_products)

#Load
fp1=open('products.json','w')
json.dump(beauty_products,fp1)
print("New JSON file Created succesfully")