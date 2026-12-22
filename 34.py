#     0     1     2   3   4     5           6         7             
data=[12,"sanjay",12,45,"one","s a na j ay",23.45,[200,12,200,300]]
fruits=["apple","kiwi","banana"]
num=[1,23,45,4,1,23,4]

dupdata= data.copy()# shallow copy


print(data)
print(dupdata)

data[0]=122

print("chaning happend here : ",data)
print("not here: ",dupdata)

  
 

