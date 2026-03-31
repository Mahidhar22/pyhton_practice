letters=['a','b','c']
print(letters)
letters.clear() #remove whole list 
print(letters)

numbers=[1,2,5,3,4,6,7,5,9]
numbers.remove(5) #remove first value it encounters which mathces
print(numbers)

removed_numbers=[]
removed_numbers=numbers.pop() #removes last value from list.
print(removed_numbers)
print(numbers)

removed_numbers=numbers.pop(2) #remove a variable with indexed number
print(removed_numbers)
print(numbers)

matrix= [
        ['a','b','c','d'],
        [1,2,3,5],
        [True,None,False,None]
]
matrix.remove([1,2,3,5]) #remove a value mentioned
#matrix.pop() #remove one last list 
matrix[1].pop() #remove the last value in second list in the matrix
print(matrix) 

