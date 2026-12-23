age=20
weight=50

# check age and weight both are valid print donate the blood
# if age is not match print invalid age
# if weight is not match print under weight



if(age>=18):
    if(weight>=50):
        print("donate the blood")
    else:
        print("under weight")
else:
    print("invalid age")



task:
    read: username
    read: password

uname=sanjay, pass=123 => good
uname=sanjayy, pass=1231 => both are wrong
uname=sanjay, pass=1232 => password is incorrect
uname=sanjayy, pass=123 => username is incorrect

'''if(age >=18 and weight>=50):
    print("donate the blood")
else:
    print("can't donate the blood")'''

