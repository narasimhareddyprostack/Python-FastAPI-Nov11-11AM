#read emp.csv file and print all employees
import csv 

fp=open('emp.csv','r')
emp_reader=csv.reader(fp)
emp_data=list(emp_reader)
employees=emp_data[1:]
#print all employee names

for emp in employees:
    print(emp[1])
    #print(emp)