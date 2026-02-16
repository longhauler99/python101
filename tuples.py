# Tuples are used to store multiple items in a single variable.
# Tuple is one of 4 built-in data types in Python used to store collections of data, the other 3 are List, Set, and Dictionary, all with different qualities and usage.
# A tuple is a collection which is ordered and unchangeable.
# Tuples are written with round brackets.

thistuple = ("apple", "banana", "cherry", "apple", "cherry")
# print(thistuple)

# Tuple Length
# ---------------------------------------------------------------------- #

# thistuple = ("apple", "banana", "cherry", "apple", "cherry")
# print(len(thistuple))

# To create a tuple with only one item, you have to add a comma after the item, otherwise Python will not recognize it as a tuple.
# Tuple items can be of any data type
# tuple1 = ("apple", "banana", "cherry")
# tuple2 = (1, 5, 7, 9, 3)
# tuple3 = (True, False, False)

# The tuple() Constructor
# ---------------------------------------------------------------------- #

# thistuple = tuple(("apple", "banana", "cherry", "apple", "cherry"))
# print(thistuple)

# Access Tuple Items
# ---------------------------------------------------------------------- #

# print(thistuple[-1])
# print(thistuple[2:5])
print(thistuple[:4])
