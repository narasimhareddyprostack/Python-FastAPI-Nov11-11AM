fp=open('emp.txt','r')
#file pointer properties

print(fp.name)
print(fp.mode)       #r
print(fp.readable()) #True
print(fp.writable()) #False

print("Before Closing")
print(fp.closed)     #False
print("After closing")
fp.close()      
print(fp.closed)    #True
