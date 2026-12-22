#String formatting


name="dena"
age=32

#My name is dena and age is 32

print("My name is",name,"age is",age)

print("My name is "+name+" age is",age)


gender=input("enter the gender:")

print("My name is {} and age is {} my gender is {}".format(name,age,gender))


person={

"name":"sanjay",
"course":"AI",
"age":23

    }
print(person)
print(type(person))

print(person["age"],type(person["age"]))
print(person["course"])

print("My name is {name}  and age is {age} my course is {course} ".format_map(person))

