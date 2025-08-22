"""
Dictionary lookup and update

"""

print("Dictionary Lookup")
print("=====================================")

cipher = {'p': 'o', 'y': 'h', 't': 'n', 'h': 't', 'o': 'y', 'n': 'p'}

print(cipher)

#use indexing with keys to access values
print(cipher['t'])
print(cipher['n'])

def encrypt(cipher, word):
    """encrypt word using cipher"""
    encrypted = ""
    for char in word:
        encrypted += cipher[char]
    return encrypted

python = "python"
enc = encrypt(cipher, python)
print(python, enc)
print("=====================================")

#It is an error to use a key that is not in the dictionary
#print(cipher[1]) will return an error

#To avoid this, we can use the get method
print("Using get method")
print(cipher.get('t'))
print(cipher.get(1))
print(cipher.get(1, 'z')) #default value

print("=====================================")
print(cipher)
#Modify an existing key->value mapping
cipher['p'] = 'q'
print(cipher)
#create a new key->value mapping
cipher['r'] = 'z'
print(cipher)
#
enc2 = encrypt(cipher, python)
print(python, enc, enc2)

print("=====================================")
#Checking Keys
"""
Checking for keys in a dictionary.
"""

print("using 'in' operator")
print("=====================================")

mapping = {1:5, 8: -3, 7: 22, 4: 13, 22:17}

# keys; will return true
print(1 in mapping)
print(8 in mapping)

#values; may return false
print(5 in mapping)
print(-3 in mapping)

#Both keys and values
print(22 in mapping)

#Neither a key nor a value
print(82 in mapping)

print("")

print("protecting from Errors")
print("=====================================")

keys = [8, 14, 22, 25]

for key in keys:
    if key in mapping:
        print(key, mapping[key])
    else:
        print("{} not in mapping".format(key))

print("")

print("Issues with Keys")
print("=====================================")

#Be careful with what you use as keys!
#When creting a dictionary, always use the same type
#of object for keys (e.g. all strings or all integers)
#Using different types of objects as keys can lead to
#unexpected results

mapping = {4.0: 2, 'a': 3, True: 'true', False: 9}
print(mapping)

mapping[1] = 7
print(mapping)
mapping[0] = 'false'
print(mapping)
mapping[4] = 7
print(mapping)
mapping['A'] = 'abc' #This will add a new mapping with the key[A] and value['abc']
#the 'in' operator is for checking keys, NOT values
print(mapping)

"""
Handling Dictionary Errors
"""
print("=====================================")
#Three examples of dictionaries - note that dictionary keys in Python muse be 
#immutable objects (e.g. strings, numbers, tuples)

simple_dict = {"Joe": 1, "Scott": 2, "John" : 3}
print(simple_dict)

#bad_dict = {["Joe", "Warren"] : 1, ["Scott", "Rixner"] : 2, ["Jogn", "Greiner"] : 3}
#print(bad_dict)
#This will raise an error
#This is because lists [] are mutable objects
#and cannot be used as keys in a dictionary
#The following will work

good_dict = {("Joe", "Warren") : 1, ("Scott", "Rixner") : 2, ("John", "Greiner") : 3}
print(good_dict)
#This will work because tuples () are immutable objects
#and can be used as keys in a dictionary

# Examples of dictionary lookup
print(simple_dict["Joe"])
print(simple_dict["Scott"])
#print(simple_dict["Stephen"])
print(good_dict[("Joe", "Warren")])
print(good_dict[("John", "Greiner")])

# Custom code for looking up keys that may not always be present

def lookup(my_dict, my_key, default_value = None):
    """
    Given dictionary my_dict and key my_key,
    return my_dict[my_key] if my_key is in my_dict
    otherwise return default_value
    """
    if my_key in my_dict:
        return my_dict[my_key]
    else:
        return default_value
    
simple_dict = {"Joe": 1, "Scott": 2, "John" : 3}
print(lookup(simple_dict, "Joe", -1))
print(lookup(simple_dict, "Stephen", -1))
print(simple_dict.get("Stephen")) #Default value if parameter is omitted is None

#can achieve the same result using the get method
print(simple_dict.get("Joe", -1))
print(simple_dict.get("Stephen", -1))
#This will return None if the key is not found
#This will return -1 if the key is not found
#This will return the value if the key is found

