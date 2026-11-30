fp1=open("loc.jpeg",'rb')
image_data=fp1.read()

fp2=open('address.jpeg','wb')
fp2.write(image_data)
print("New Image Created Successfully")