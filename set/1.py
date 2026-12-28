# set 
# A set is an unordered collection of unique elements.
# set is created using curly bracket 

"""Characteristics of Sets
1. Sets contain unique elements.
2. Sets are mutable.
3. Sets do not support indexing.
4. Sets do not allow duplicate elements.
5. Sets are useful for mathematical operations."""

a = {10, 20 ,30, 30}
b = {40, 50, 60, 30} 


print(a)  # outpuot is only 10, 20, 30  because set doesnt allow dublicate element 
print(type(a)) 

# union represent by this symbol --> | 
# intersection represent by this symbol --> & 

print(a | b)
print(a & b) 

#Difference between two set 

print(a - b) 

# to create an empty set use set() this not  a = {} this because {} this represend disctonary 

#Explicit and implisit conversion 
#Implicit conversion --> when we give to value a = 20 and b = 5.5 by multiply these a and b we get float value hear a is integer and b is float but hear output in float 

# Explicit conversion --> When a programmer manually converts a data type, it is called explicit type conversion or type casting.

# for more explisit and implicit go 2.py
