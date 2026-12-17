#Extract data from Rest API
import requests
api_url='https://dummyjson.com/products'

product_resp=requests.get(api_url)
product_data=product_resp.json()

status_code=product_resp.status_code
products=product_data['products']

print(status_code)
print(len(products))