
#=

#<,>,<=,>=,==,!=
a=  input('Enter the data') 

if (a.isdigit() and int(a)==1):
    print("chips")

elif (a.isdigit() and int(a)==2):
    print("cool drink")

elif (a.isdigit() and int(a)==10):
    print("biscuts")

elif ( (a.isdigit() and a=="b") or (a.isalpha() and a=='b')):
    print('alph')

    
else:
    print("Invlid")
   

print("im outside of the block")
