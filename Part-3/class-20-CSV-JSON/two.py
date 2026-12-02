#read emp.csv file and print all employees
import csv 
fp=open('emp.csv','r')
emp_reader=csv.reader(fp)

employees=list(emp_reader)[1:]
print(employees)
fp.close()