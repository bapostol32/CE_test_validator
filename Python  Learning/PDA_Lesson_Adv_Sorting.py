"""Advanced Sorting"""

import random

# Easily create a shuffled list of numbers
data = list(range(10)) # This creates a list with a range 0-9
random.shuffle(data)
print("shuffle data:", data)

# Sort the list of numbers
data.sort()
print("ascending sort:", data)
data.sort(reverse=True)
print("descending sort:", data)

# Creae a list of tuples
# using list comprehension that iterates through all of 
# the items in data (currently sorted in descending order) 
# and creates a tuple with each item and
# a randomly selected number using random.randrange() with
# arguments 3 and 15 (numbers will include 3 up to but NOT including 15)
datatups = [(item, random.randrange(3, 15)) for item in data]

# Sort the list
datatups.sort()
print("sorted data tuples:", datatups)
# Sort the list by the second item in each tuple
# sort has a keyword argument called key which takes a function
# in this case, a lambda function that takes a single argument (pair)
# and returns the second item in the tuple (pair[1])
# This will sort the list of tuples by the second item in each tuple
# Note that this does not change the original list
# a lambda is very useful here because it is a simple function
# that is defined in place and does not need to be reused
# and returns a new sorted list
datatups.sort(key=lambda pair: pair[1])
print("sorted by second item:", datatups)

# This sorts it by the product
# 
datatups.sort(key=lambda pair: pair[0] * pair[1], reverse=True)
print("sorted by product:", datatups)

# Shuffle it again
random.shuffle(datatups)
print("shuffled tuples:", datatups)

# Use sorted to sort the list
newdata = sorted(datatups, key=lambda pair: pair[1], reverse=True)

