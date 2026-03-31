letters=['a','b','c']
copy_lts=letters.copy()
letters.pop()
copy_lts.append('e')
print(letters)
print(copy_lts)

matrix=[
       ['a','b'],
       ['c','d']
]
matrix_copy=matrix.copy()

matrix_copy[0].append('x')

print(matrix)
print(matrix_copy)