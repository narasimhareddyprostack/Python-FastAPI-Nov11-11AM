#Read emp.csv file and write into user.csv file
import csv 
fp1=open('emp.csv','r')
fp2=open('user.csv','w',newline="")
emp_reader=csv.reader(fp1)
employees=list(emp_reader)[1:]

#write employes into new csv file
csv_wr=csv.writer(fp2)
#create csv header
csv_wr.writerow(['uid','uname','email','age','city'])
#write data into csv file
csv_wr.writerows(employees)
print("New CSV file Created")