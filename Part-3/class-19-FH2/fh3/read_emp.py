import csv 
fp=open('emp.csv','r')
emp_data=csv.reader(fp)

print(emp_data)

employees=list(emp_data)
print(employees)
print(employees[1:])


for emp in employees[1:]:
    print("Employee Id-",emp[0],"and Name:",emp[1])