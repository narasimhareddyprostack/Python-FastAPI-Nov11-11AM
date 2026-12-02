#read emp.csv file and print all male employees
import csv 

fp=open('emp.csv','r')
emp_reader=csv.reader(fp)
emp_data=list(emp_reader)
employees=emp_data[1:]
#print all employee names

for emp in employees:
    if emp[3] == "Male":
        print(emp[1])