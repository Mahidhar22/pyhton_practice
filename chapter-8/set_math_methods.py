m={11,34,56,12}
b={56,12,64,23}
print(m.union(b)) #merging two set and print only unique values
print(m|b) #uninon shortcut

print(m.intersection(b)) #common value from both the set unqie values
print(m & b)#short cut to common values unique values

print(m.difference(b)) #print value only from m set
print(m-b)#short cut to unique value m set
print(b-m)#short cut to unique value from set b

print(m.symmetric_difference(b))#prints all the unique value in the both set which are not common
print(m ^ b) #shortcut for above

print(m.issubset(b))# true if all value in one set is present in another set
print(m.issuperset(b)) #oposite to above subset true
print(m.isdisjoint(b)) #true if value are unique and nothing in common in both set
