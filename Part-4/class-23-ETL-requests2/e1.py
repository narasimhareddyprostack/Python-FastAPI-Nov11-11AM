import requests

photo_resp=requests.get('https://jsonplaceholder.typicode.com/photos')
status_code=photo_resp.status_code

photos=photo_resp.json()
print(len(photos))