#Extract data from API
import requests,json
product_resp=requests.get('https://dummyjson.com/products')
products=product_resp.json()['products']

#Tranform according to json,csv 
beauty_products=[]
for prod in products:
    if prod['category']=="beauty":
        beauty_products.append({
                                "pid":prod['id'],
                                "pname":prod['title'],
                                "price":prod['price'],
                                "category":prod['category']
                                
                                })

print(beauty_products)

#Load
fp1=open('products.json','w')
json.dump(beauty_products,fp1)
print("New JSON file Created succesfully")