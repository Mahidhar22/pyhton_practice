letters= ['s','a','m']
letters.sort()#assending sort by default
print(letters)
letters.sort(reverse=True)#desnding order sort 
print(letters)

matrix = [
     ['s','a','m'],
     ['x','z','y'],
     ['b','c','a']
]
matrix.sort() #sort all list inside based on first value if first value are same then compare second value

print(matrix)
matrix[-1].sort()
print(matrix)

matrix = [
     ['s','a','m'],
     ['x','z','y'],
     ['b','c','a']
]

new_matrix=sorted(matrix)
print(matrix)
print(new_matrix)

letters= ['s','a','m']
letters.reverse()
print(letters)

new_letters=list(reversed(letters))
print(new_letters)