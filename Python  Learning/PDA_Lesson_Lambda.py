"Anonymous functions: Lambda expressions"

# A lambda expression is a way to create a small anonymous function.
# It can take any number of arguments, but can only have one expression.
# The expression is evaluated and returned when the function is called.

import random

# Easily create a list of numbers
data = list(range(10))
print("range data:", data)

def square(val):
    "takes the input and squares it"
    return val ** 2

"""Square all numbers in the list"""
squares = list(map(square, data))
print("squares:", squares)

"""Double all numbers in the list"""
# A lambda is a single expression function
# that is defined in place
doubles = list(map(lambda num: num * 2, data))
print("squares:", squares)

"""Create a list of random numbers (List comrehension)"""
# uses square brackets to show that it is a list
# random.randrange() is a function that picks a random integer 
# in a range from the first number up to but not including the second number
# 
# Lambda functions can take any number of arguments
# but can only have one expression
# in this context the range is from 2 to (user input number) + 3
# range(10) creates a list of numbers from 0 to 0
# so the random range is from 2 to 3, 4, 5, ..., 12
#
# the list comprehension iterates through each number in range(10)
# and calls random.randrange(2, num+3) to get a random number in that
# range and adds it to the list
randnums = [random.randrange(2, num+3) for num in range(10)] 
print("random numbers:", randnums)

"""Create a list of tuples"""
# In this lambda function it takes two arguments (num1 from data [line 10]
# and num2 from randnums [line 41]
# and creates a tuple from them
tups = list(map(lambda num1, num2: (num1, num2), data, randnums))
print("tuples:", tups)
# Remember that the map() function take a function and applies it 
# to every item in an iterable (such as a list or tuple) and
# returns a map object which can be converted into a list, tuple, etc.
# can be a regular function or a lambda function

"""Create a list of the min values in the tuples"""
# In this lambda function it takes two arguments (num1 and num2 from tups)
# and returns the minimum of the two
# This lamba takes a single argumnent which is a tuple (pair)
# and returns the minimum of the two values in the tuple
min = list(map(lambda pair: min(pair[0], pair[1]), tups))
print("minimums:", min)

"""Create a list only of tuples where the second item is less than the first"""
# the filter() function takes a function and an iterable
# and returns an iterator with the items from the iterable
# for which the function returns True
# In this lambda function it takes a single argument (a tuple)
# and returns True if the second item is less than the first
newtups = list(filter(lambda pair: pair[1] < pair[0], tups))
print("filtered:", newtups)