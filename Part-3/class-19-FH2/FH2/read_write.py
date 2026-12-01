fp1=open('emp.txt','r')
data=fp1.read()
#print(data)
fp2=open('user.txt','a')
fp2.write(data)

print("New File Created successfully")