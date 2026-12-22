from datetime import datetime


data=input("Enter the date (DD-MM-YYYY):")

d=datetime.strptime(data,"%d-%m-%Y").date()
 
 

print(d)

print(type(d))

 
