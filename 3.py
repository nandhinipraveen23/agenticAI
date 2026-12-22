from datetime import datetime


data=input("Enter the date (DD-MM-YYYY):")

d=datetime.strptime(data,"%d-%m-%Y") # string to date

newdate=d.strftime("%Y %m %d") # date to string

'''
%d - Day
%m - Month
%Y(upper) - 4-digit year
%y(lower) - 2- digit year
%B (Full month name)
%b (Short month name)


strptime  -> String  to Date

strftime  -> Date  to Strig
'''

print(d)

print(type(d))

print(newdate)
print(type(newdate))
