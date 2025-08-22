"""importing the csv module into python"""

import csv

def read_csv_fieldnames(filename, separator, quote):
    """function to read the fieldnames from csv file"""
    # by using the open() function, we ensure that the file is properly closed after its suite finishes
    # mode='r' is for reading, newline='' is to handle line breakes so unnecessary spaces are not added
    with open(filename, newline='') as csvfile:
        reader = csv.DictReader(csvfile, delimiter=separator, quotechar="")
        for row in reader:
            print(row)
        return reader.fieldnames
read_csv_fieldnames('table1.csv, ',', "')
# def read_csv_as_list_dict(filename, separator, quote):
#     """function to read the csv file into a list of dictionaries"""
#     # by using the open() function, we ensure that the file is properly closed after its suite finishes
#     # mode='r' is for reading, newline='' is to handle line breakes so unnecessary spaces are not added
#     with open(filename, mode='r', newline='') as csvfile:
#         reader = csv.DictReader(csvfile, delimiter=separator, quotechar="")
#         table = []
#         # iterate over each row in the csv file
#         # each row is a dict where keys are column names
#         # and values are the corresponding values in that row
#         for row in reader:
#             table.append(row)
#         return table
    
# def read_csv_as_nested_dict(filename, keyfield, separator, quote):
#     """function to read the csv file into a nested dictionary"""
#     with open(filename, mode='r', newline='') as csvfile:
#         reader = csv.DictReader(csvfile, delimiter=separator, quotechar="")
#         #empty dictionary for nested dict
#         nested_dict = {}
#         # iterate over each row using the keyfield as the inner key
#         # and the entire row as the value
#         for row in reader:
#             nested_dict[row[keyfield]] = row
#         # returns the nested dictionary
#         return nested_dict

# def write_csv_from_list_dict(filename, table, fieldnames, separator, quote):
#     """function to write a list of dicts to a csv file"""
#     with open(filename, 'w', newline='') as csvfile:
#         writer = csv.DictWriter(csvfile, fieldnames=fieldnames, delimiter =separator, quotechar="", quoting=csv.QUOTE_MINIMAL)
#         writer.writeheader()
#         for row in table:
#             writer.writerow(row)
