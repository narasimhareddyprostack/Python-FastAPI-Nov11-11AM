#read emp.csv file and print all employees
import csv 
fp=open('emp.csv','r')
emp_reader=csv.reader(fp)

emp_data=list(emp_reader)

print(emp_data)
employees=emp_data[1:]
print(employees)
fp.close()