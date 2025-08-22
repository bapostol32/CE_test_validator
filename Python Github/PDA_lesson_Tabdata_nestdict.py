"""
Tabular data a nested dictionaries
"""

# Top 10 software products with the most 
# vulnerabilities in 2017 (through August)
# from www.cvedetails.com

vulnerabilities2017 = {                            # Inside this dictionary, For every {key:} 'product' (e.g. 'Android'), is 
    'Android': {'vendor': 'Google',                # the {:values} which in this case contain another dictionary
                'type': 'Operating System',        # PROBLEM: this requires you to know the details of the
                'number': 564},                    # dictionary ahead of time
    'Linux Kernel': {'vendor': 'Linux',
                     'type': 'Operating System',
                     'number': 367},
    'Imagemagick': {'vendor': 'Imagemagick',
                    'type': 'Application',
                    'number': 307},
    'iPhone OS': {'vendor': 'Apple',
                  'type': 'Application',
                  'number': 290},
    'Mac OS X': {'vendor': 'Apple',
                 'type': 'Operating System',
                 'number': 210},
    'Windows 10': {'vendor': 'Microsoft',
                   'type': 'Operating System',
                   'number': 195},
    'Windows Server 2008': {'vendor': 'Microsoft',
                            'type': 'Operating System',
                            'number': 187},
    'Windows Server 2016': {'vendor': 'Microsoft',
                    'type': 'Operating System',
                    'number': 183},
    'Windows Server 2012': {'vendor': 'Microsoft',
                            'type': 'Operating System',
                            'number': 176},
    'Windows 7': {'vendor': 'Microsoft',
                  'type': 'Operating System',
                  'number': 174}
}

# Display vulnerabilities table
print("Product               Vendor        Type                 Number        ")
print("------------------------------------------------------------------")

for product, values in vulnerabilities2017.items():
    row = "{:21}{:13}{:18}{:8}".format(product,
        values['vendor'],
        values['type'],
        values['number'])
    print(row)

print("")

# Finding/selecting items

# How many vulnerabilities does Windows 7 have?
print(vulnerabilities2017['Windows 7']['number'])
# ^ This uses dictionary indexing to get the number of vulnerabilities
# of Windows 7
# The first index ['Windows 7']is the product name 
# (^this brings you the correct row^), 
# and the second index['number'] is the number of vulnerabilities 
# (^this brings you the correct column^)

# What product had the most vulnerabilies?
# Task: loop over the elements in the number column to find the product with the most vulnerbalities
maxproduct = None # currently unknown which product has the most vulnerabilities
maxnumber = -1    # set to -1 so that any number is greater than this
for product, values in vulnerabilities2017.items():
    if values['number'] > maxnumber:
        maxproduct = product
        maxnumber = values['number']
print(f"The product with the most vulnerabilities is: {maxproduct}, with {maxnumber} vulnerabilities!") 