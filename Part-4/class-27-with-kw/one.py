fp=open('abc.txt','r')
#print all file pointer properties
print(fp.name)
print(fp.mode)
print(fp.readable())
print(fp.writable())
print("Before Closing",fp.closed)
#how to close the file
fp.close()
print("After Closing", fp.closed)
