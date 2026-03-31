items=[1,3,5,8,59]
for item in items:
    if item %2==0:
        print("Even Nubmer found:",item)
        break
else:
    print("All nubmer are odd")    

names=['Kurama','isobu','tonoki','sengoku']

for name in names:
    if name is None or name == "":
        print ("Missing name")
        break
else:
    print("All name are verified")
