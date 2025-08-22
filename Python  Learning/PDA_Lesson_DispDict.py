"""
More Methods To Work With Dictionaries
"""
NAME_DICT = {"Warren" : "Joe", "Rixner" : "Scott", "Greiner" : "John"}

def run_dict_methods():
    """
    Run some simple examples of calls to dictionary methods
    """

    # Note that these methods return an iterable object (similar to range())
    print(NAME_DICT.keys())  # this method returns the key in a {key:value} pair
    print(NAME_DICT.values())# this method returns the value in a {key:value} pair
    print(NAME_DICT.items()) # this method returns the entire {key:value} pair
    print()
    #These functions ^ return an iterable object, not a list

    # The following functions return a list of the keys, values, or items
    # These objects can be converted to lists
    print(list(NAME_DICT.keys()))  
    print(list(NAME_DICT.values()))
    print(list(NAME_DICT.items())) 

run_dict_methods()

def print_dict_keys(my_dict):
    """
    Print the contents of a dictionary to the console in a 
    readable form using the keys() method
    """
    print("Printing dictionary", my_dict, "in readable form")
    for (key, value) in my_dict.items():
        print("Key =", key, "has value +", value)
