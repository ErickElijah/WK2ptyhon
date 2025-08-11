#empty list
list = []

#Append Elements
list.append(10)
list.append(20)
list.append(30)
list.append(40)

#Insert 15 at the second position
list.insert(1,15)

#Extend with [50,60,70]
list.extend([50,60,70])

#Remove the last element
list.pop()

#Sort the list in ascending order
list.sort()

#Find and print the index of value 30
index_of_30 = list.index(30)

print("Index of 30:", index_of_30)