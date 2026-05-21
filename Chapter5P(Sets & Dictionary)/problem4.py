s = set() 
s.add(20) 
s.add(20.0) 
s.add('20')

print(len(s))
print(s)

# python treats 20 and 20.0 as the same value
# Python compares their values numerically when using ==.