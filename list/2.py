kaho = [12, 34, 23, 34 ,56 , 23, 23, 23]

print(kaho[1])
print(kaho[2])
print(kaho[2])



# list are mutable so we can change their element 

kaho[1] = 100 

print(kaho) 
# hear the kaho list is [12, 100, 23, 34, 56] 

# adding element to list 

# append() == add one elemnt at end

kaho.append(40)

print(kaho) 

# insert() -- add an element at specific index 
kaho.insert(1, 200) 
print(kaho) 


# clear() -- it remove all elements
kaho.clear()

print(kaho)

print(kaho.count(23)) 