def unpack_tuple(tup):
    a, b, *rest = tup
    return a, b, rest

tup = (10, 20, 30, 40)
a, b, rest = unpack_tuple(tup)
print("a:", a) 
print("b:", b)  
print("rest:", rest) 

unpack_tuple() 
