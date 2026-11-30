fp=open('abc.txt','r')
data=fp.readlines()
print(data)

for line in data[0:2]:
    print(line)