"""Converting a dict to list"""


gpadict = {"Tamika Barker": 3.9, "Elmer Brasher": 2.8, "Raymond Hathaway": 3.3, "Rebekah Bailey": 3.5}
def dict2list(gpadict):
    """Convert a dict to a list of tuples"""
    return [(key, value) for key, value in gpadict.items()]
gpalist = dict2list(gpadict)
print(gpalist)

