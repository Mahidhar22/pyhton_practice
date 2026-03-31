import copy

matrix=[
       ['a','b'],
       ['c','d']
]
matrix_copy=copy.deepcopy(matrix)
matrix.pop()
matrix_copy[0].append('x')

print(matrix)
print(matrix_copy)