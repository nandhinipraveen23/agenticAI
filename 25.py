#     0     1     2   3   4     5       6         7
data=[12,"sanjay",12,45,"one","sanjay",23.45,[100,200,300]]
fruits=["apple","kiwi"]
print(data[5],type(data[5]))

print(data[5][1:4])

print(data[7][1], type(data[7]))

data.append(1000) # it helps to add the data in the end of the list

data.append(fruits)

data.append("hello")

print(data)

data[7].append(2000)

print(data)


