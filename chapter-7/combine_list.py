letters=['a','b','c','d']
numbers=[2,3,4,5,6]
comb=letters+numbers #directly added/combined two list
print(comb)
combine=[letters,numbers] #combined by seperated according to list they are from
print(combine)

numbers.extend(letters) #no need to create a new thrid list 
print(numbers)
print(letters)

zipped=list(zip(letters,numbers))
print(zipped)