#     0     1     2   3   4     5       6         7             
data=[12,"sanjay",12,45,"one","sanjay",23.45,[100,200,300]]

fruits=["apple","kiwi"]

print(data)


data.insert(4,fruits) #index, data

#     0     1     2   3        4            5       6     7         8     
#data=[12,"sanjay",12,45,["apple","kiwi"],"one","sanjay",23.45,[100,200,300]]


data[8].insert(0, 1000)
print(data)

 

