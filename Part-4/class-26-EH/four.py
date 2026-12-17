fp=None
try:
    fp=open('abc.txt','r') 
    data=fp.read()
    print(data)

except:
    fp=open('default.txt','r')
    data=fp.read()
    print(data)
    
finally:
    fp.close()


