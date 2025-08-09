#Week 2 python assignment

#1) Create an empty list called my_list.

my_list = []

#2) Append the following elements to my_list: 10, 20, 30, 40.

my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40) 

#3) Insert the value 15 at the second position in the list.

my_list.insert(1, 15)

#4) Extend my_list with another list: [50, 60, 70].

my_list2 = [50, 60, 70] #creating another list

my_list.extend(my_list2) #Extending my_list with my_list2

#5) Remove the last element from my_list.

my_list.pop(-1)  # Removes the last element (70)

#6) Sort my_list in ascending order.

my_list.sort()  # Sorts the list in ascending order
my_list.sort(reverse=True)  # Sorts the list in descending order

#7) Find and print the index of the value 30 in my_list.
index_of_30 = my_list.index(30)  # Finds the index of the value 30
print("Index of 30:", index_of_30)  # Prints the index of 30

#End of the assignment



