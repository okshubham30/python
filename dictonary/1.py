# dictionary --  a disctonary is a collection of data which store key values 
# it create using {} (curley) brackets 
"""Characteristics of Dictionary
1. Stores data in key-value pairs.
2. Mutable.
3. Keys must be unique.
4. Keys must be hashable.
5. Values can be duplicated.
6. Preserves insertion order in modern Python."""


student = {
    "name" : "KRITARTH" ,
    "age" : 18,
    "branch" : "CSE" , 
    " rolle number" : 65 
    
} 

print(student) 
print(student["name"])  # KRITARTH 
print(student["age"])   # 18

print(student.get("name"))  # KRITARTH


# IMPORTANT DICTIONARY METHOD 

"""Important Dictionary Methods
Method	Purpose
keys()	Returns all keys
values()	Returns all values
items()	Returns key-value pairs
get()	Returns value for a key
update()	Updates dictionary
pop()	Removes specified key
clear()	Removes all elements"""


print(student.keys()) 
print(student.values())
print(student.items())

"""output is 

dict_keys(['name', 'age', 'branch', ' rolle number'])
dict_values(['KRITARTH', 18, 'CSE', 65])
dict_items([('name', 'KRITARTH'), ('age', 18), ('branch', 'CSE'), (' rolle number', 65)])"""