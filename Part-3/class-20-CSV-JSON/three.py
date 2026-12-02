#read emp.csv file and print all employees
import csv 

employees=list(csv.reader(open('emp.csv')))[1:]
print(employees)
