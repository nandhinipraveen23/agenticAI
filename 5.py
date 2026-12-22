from datetime import datetime


data=input("Enter the time (HH:MM:SS):")

d=datetime.strptime(data,"%H:%M:%S").time()
 
'''
%H - 24h format
%I - 12hr format

%M minutes
%S Seconds
%p AM/PM

'''

print(d)

print(type(d))

 
