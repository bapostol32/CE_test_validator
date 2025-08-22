"""Sorting in Python"""
# You can call a sort method on a list
# and want to sort the data inside it
# OR you can call the sorted function
# and it will return a new sorted list
# leaving the original data unchanged
# using the dictionary comprehension to create a 
# dictionary of squares
# and then sort the dictionary keys
# showing that the original dictionary is unchanged

import random

#easily create a list of numbers
data = list(range(10))
print("range data:", data)

#randomly shuffle those numbers
random.shuffle(data)
print("shuffled data:", data)

# Sort the list of numbers
data.sort()
print("sorted data:", data)

# Shuffle it again
random.shuffle(data)
print("shuffled data:", data)

# Use sorted to sort the list 
newdata = sorted(data)
print("data after sorted:", data)
print("returned from sorted:", newdata)

# Convert into a tuple
dataup = tuple(data)
print("data tuple:", data)

# You cannot sort a tuple in place
# dataup.sort() # This will give an error

# But you can use sorted to return a sorted list
newdataup = sorted(dataup)
print("returned from sorted:", newdataup)
# The original tuple is unchanged

# Create a dictionary of squares (dictionary comprehension)
datamap = {key: key ** 2 for key in dataup}
print("data dictionary:", datamap)

# Use sorted to sort the dictionary
sortmap = sorted(datamap)
print("return from sorted:", sortmap)
# The original dictionary is unchanged
# Note that sorting a dictionary sorts its keys

