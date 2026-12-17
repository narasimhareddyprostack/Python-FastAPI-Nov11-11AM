with open("abc.txt",'r') as fp:
    #print all file pointer properties
    print(fp.name)
    print(fp.mode)
    print(fp.readable())
    print(fp.writable())
    
    print(fp.read())


print("File closing Status:",fp.closed)