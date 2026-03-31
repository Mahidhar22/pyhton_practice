numbers=[1,2,3,4,5,6,7,5]
print("Max:",max(numbers))
print("Min:",min(numbers))
print("Sum:",sum(numbers))
print("length:",len(numbers))

print("ALL:",all(numbers))
print("ALL:", all([1,2,8]))
print("ALL:",all(['n','','c']))
print("ALL:",all([0,0]))

print("Any:",any(numbers))
print("Any:", any([1,2,8]))
print("Any:",any(['n','','c']))
print("Any:",any([0,0]))

print("count:",numbers.count(5))
print("Index:",numbers.index(5)) #return the first index of the value mentioned

list1=[5,3,1]
list2=[1,3,1]

print(list1==list2)
print(list1>list2)