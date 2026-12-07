import requests
product_resp=requests.get('https://dummyjson.com/products')
status_code=product_resp.status_code
print(status_code)

products_data=product_resp.json()
print(type(products_data))

products=products_data['products']
print(len(products))