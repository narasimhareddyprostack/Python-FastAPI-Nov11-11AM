#Extract data from Rest API
import requests,mysql.connector,csv,json 
api_url='https://dummyjson.com/products'
product_resp=requests.get(api_url)
products=product_resp.json()['products']
print(len(products))

#Tranform
beauty_products=[]
for prod in products:
    if prod['category']=="beauty":
        beauty_products.append((prod['id'],
                                prod['title'],
                                prod['price'],
                                prod['category'],
                                prod['rating']))

print(len(beauty_products))        
print(beauty_products)        

#Load data into mysql table and new csv file.
dbcon=None
cursor=None 
try:
    dbcon=mysql.connector.connect(host='localhost',user='root',password='root',database='db17')
    cursor=dbcon.cursor()
    sql_st='''
            INSERT INTO products(pid,pname,price,category,rating)
            values
            (%s,%s,%s,%s,%s);
          ''' 
    cursor.executemany(sql_st,beauty_products)
    dbcon.commit()
    print("Product Data Inserted Successfully")
except Exception as err:
    print(err)

finally:
    if cursor is not None:
        cursor.close()
    if dbcon is not None:
        dbcon.close()

fp1=open('products.csv','w',newline='')
csv_wr=csv.writer(fp1)
#Write CSV Header        
csv_wr.writerow(['pid','product_name','price','category','price'])
#write product data into csv file
csv_wr.writerows(beauty_products)
print("New CSV File Created succesfully")