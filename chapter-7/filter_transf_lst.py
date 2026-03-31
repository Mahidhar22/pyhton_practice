letters=['a','b','c','',False,None]
print(list(filter(None,letters))) #clean the data by making the list only has strings
print(list(filter(bool,letters))) #same as above

itm=['sql','123','java','56']
print(list(filter(str.isalpha,itm)))

for i in filter(str.isalpha,itm):
    print(i)