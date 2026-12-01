import csv 

fp=open('emp.csv','r')
emp_list=csv.reader(fp)
print(emp_list)
print(type(emp_list))

for emp in emp_list:
    print(emp[1])