#creating an empty list
my_list = []

#append values to my_list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

#inserting a value
my_list.insert(1, 15)

#extending a list
my_list.extend([50, 60, 70])

#removing the last value from my_list
my_list.pop(-1)

#sorting my_list in ascending order
my_list.sort()

#find and print the index of a value
index = my_list.index(30)

print(f"The index of 30 is: {index}")
