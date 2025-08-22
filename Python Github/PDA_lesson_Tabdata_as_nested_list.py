"""
Tablular data as a nested list
"""
# Programming Language populatity, from www.tiobe.com/tiobe-index
popularity = [["Language", 2017, 2012, 2007, 2002, 1997, 1992, 1987],
              ["Java", 1, 2, 1, 1, 15, 0, 0],
              ["C", 2, 1, 2, 2, 1, 1, 1],
              ["C++", 3, 3, 3, 3, 2, 2, 5],
              ["C#", 4, 4, 7, 13, 0, 0, 0],
              ["Python", 5, 7, 6, 11, 27, 0, 0],
              ["Visual Basic .NET", 6, 27, 0, 0, 0, 0, 0],
              ["PHP", 7, 6, 4, 5, 0, 0, 0],
              ["JavaScript", 8, 9, 8, 7, 23, 0, 0],
              ["Perl", 9, 8, 5, 4, 4, 10, 0]]


format_string = "{:<18} {:>4} {:>4} {:>4} {:>4} {:>4} {:>4} {:>4}"
# The format string is used to format the output of the table
# The format string specifies the width of each column and the alignment
# of the text in each column
# The format string uses the following syntax:
# {field_name:width:alignment}
# field_name is the name of the field to be formatted
# width is the width of the column
# alignment is the alignment of the text in the column
# takes a bunch of arguments and formats them into a string
# using each argument to fill in the {} in the string

"""
Display Languages Table
"""
headers = popularity[0]
# Since the first row is the header
# The first row of the table is the header
#PROBLEM: The header is a list, but the format string expects a string
header_row = format_string.format(*headers) 
# "*headers" expands the list into arguments
# takes the headers list and changes it into 8 different arguments that can
# pass to the format method of the format_string

print(header_row)
print("-" * len(header_row)) #puts a line under the header
# The "-" * len(header_row) creates a line of dashes that is the same length
# as the header row

#Next we iterate over the subsequent rows of the table
for language in popularity[1:]:
    print(format_string.format(*language))
# ^ this uses list slicing to get all the rows of the table except the first one
# The for loop iterates over the rows of the table
# Once again uses the format string to format the output
# Also uses the "*" operator to unpack the list into arguments
print("")
"""
Finding/selecting items
"""
# What was Python's popularity in 1997?
print("Pyton's popularity in 1997:", popularity [5][5])
# ^ This uses list indexing to get the popularity of Python in 1997
# The first index is the row index, and the second index is the column index
# PROBLEM: this requires knowing the row and column index of the item
# This is not very flexible, as the table may change in size or shape

# We can use a function to find the row and column index of the item
def find_col(table, col):
    """
    Return column index sith col header in table or -1 if col is not
    in table
    """
    return table[0].index(col)

def find_row(table, row):
    """
    Return row index with row header in table or -1 if row is not
    in table
    """
    for idx in range(len(table)):
        if table[idx][0] == row:
            return idx
    return -1

idx1997 = find_col(popularity, 1997)
idxpython = find_row(popularity, "Python")
print("Python's popularity in 1997:", popularity[idxpython][idx1997])