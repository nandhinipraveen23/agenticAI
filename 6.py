from datetime import datetime

# convert into 12hrs
data=input("Enter the time (HH:MM AM/PM):")

d=datetime.strptime(data,"%I:%M %p").time()
 
 

print(d)

print(type(d))

 
