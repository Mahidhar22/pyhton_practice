a={2,3,5,677,54,64}

a.add(56)#if the added value is duplicate then the value is discarded 
print(a)

a.update("12")#update can be done on multiple values it will accept list,strings
print(a)
a|={1,2} #shortcut to update
print(a)

a.remove(64)#remove any value mentioned if the value is not present it will block execution
print(a)

a.discard(1)#remove the value mentioned but will not block executaion if value is not present
print(a)

a.pop()#remove random value form the set
print(a)