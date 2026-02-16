# Lists are used to store multiple items in a single variable.
# A list can contain different data types
# From Python's perspective, lists are defined as objects with the data type 'list'

# mylist = ["apple", "banana", "cherry"]

# print(mylist)
# print(len(mylist))

# thislist = ["apple", "banana", "cherry"]
# thislist[1] = "blackcurrant"
# print(thislist)

# thislist.insert(2, "watermelon")
# print(thislist)

# tropical = ["mango", "pineapple", "papaya"]

# thislist.extend(tropical)
# print(thislist)

# Loop lists
# for x in thislist:
#     print(x)

# for i in range(len(thislist)):
#     print(thislist[i])

# i = 0
# while i < len(thislist):
#     print(thislist[i])
#     i = i + 1

# [print(x) for x in thislist]

# List Comprehension
# ---------------------------------------------------------------------- #

# List comprehension offers a shorter syntax when you want to create a new list based on the values of an existing list.
# fruits = ["apple", "banana", "cherry", "kiwi", "mango"]

# newlist = [x for x in fruits if "a" in x]
# newlist = [fruit.upper() for fruit in fruits if "a" in fruit]

# print(newlist)


# Sort Lists Alphanumerically
# ---------------------------------------------------------------------- #

# thislist = ["apple", "banana", "cherry", "kiwi", "mango"]
# thislist.sort() # ascending
# thislist.sort(reverse=True) #descending
# print(thislist)

# Copy Lists
# ---------------------------------------------------------------------- #

# thislist = ["apple", "banana", "cherry"]
# mylist = thislist.copy() # copy method
# mylist = list(thislist)  # list method
# mylist = thislist[:] # slice operator
# print(mylist)

# Join Lists
# ---------------------------------------------------------------------- #

list1 = ["a", "b", "c"]
list2 = [1, 2, 3]

# list3 = list1 + list2   # + operator method

# for x in list2:         # append method
#     list1.append(x)

list1.extend(list2)       # extend method

print(list1)
