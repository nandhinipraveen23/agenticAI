#     0     1     2   3   4     5       6         7             
data=[12,"sanjay",12,45,"one","sanjay",23.45,[200,100,200,300]]

 

print(data)

#data.clear()
data[7].clear()
 
print(data)

#data[7].append("one")
data[7].extend("one")

data.append(12)
data.append(34)
print(data)

 

