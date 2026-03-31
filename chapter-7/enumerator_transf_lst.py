numbers=[2,3,4,5,6]
letters=['a','b','c']
#below are interator value can be used in for loop.
print(list(enumerate(letters)))
for index,value in enumerate(letters):
    print(index,value)

print(list(reversed(letters)))  
for l in reversed(letters):
    print(l)
    
print(list(zip(letters,numbers)))

for j,k in zip(letters,numbers):
  print(j,k)