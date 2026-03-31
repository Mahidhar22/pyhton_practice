import copy
matrix=[
       ['a','b'],
       ['c','d']
]

#assignment
copy1=matrix
print("same objects ? ", matrix is copy1)

#shallow copy
copy2=matrix.copy()
print("same objects ? ", matrix is copy2)
print("same objects ? ", matrix[1] is copy2[1])

#deep copy
copy3=copy.deepcopy(matrix)
print("same objects ? ", matrix is copy3)
print("same objects ? ", matrix[1] is copy3[1])

