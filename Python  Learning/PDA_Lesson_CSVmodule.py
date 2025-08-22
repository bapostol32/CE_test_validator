"""
Using the csv module
"""

import csv

def parse(csvfilename):
    """
    Reads a CSV file names csvfilename, parses it's ontent and returnts the data within
    the file as a list of dictionaries.
    """

    table = []
    with open(csvfilename, "r") as csvfile:
        csvreader = csv.reader(csvfile, skipinitialspace = True) 
        #csv.reader is a function within the csv module that creates 
        #the csv object that you can iterate over to get each row of the csv file
        for row in csvreader:
            table.append(row)
    return table

def dictparse(csvfilename, keyfield):
    """
    Reads a CSV file named csvfilename, parses its content and returns
    the data within the file as a dictionary of dictionaries
    """
    table = {}
    with open(csvfilename, "rt", newline= '') as csvfile:
        #csv handles new lines on its own, so we can use newline=''
        #to avoid issues with different newline characters across platforms
        #the 'rt' mode is for reading text files
        #we can also use 'r' mode, but 'rt' is more explicit
        #and makes it clear that we are reading a text file
        #skipinitialspace=True will ignore spaces after the delimiter
        #which is useful if the CSV file has spaces after the commas
        csvreader = csv.DictReader(csvfile, skipinitialspace = True)
        #dictreader is inside the csv module and it reads the CSV file
        #and returns each row as a dictionary, where the keys are the
        #column names from the first row of the CSV file
        #skipinitialspace=True will ignore spaces after the delimiter
        for row in csvreader:
            table[row[keyfield]] = row
            #iterates over each row in the CSV file
            #the table is a dictionary, and cannot be appended to
            #so we use the keyfield to create a key for each row
            #the value is the row itself, which is a dictionary
            #this way we can access each row by its keyfield value
            #looko up the key value by using table[keyfield]
        return table

def print_table(table):
    """
    Print out table, which must be a dictionary of dictionaries, 
    in a nicely formatted way.
    """
    print("City")