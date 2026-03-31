names=['mahi','amma','chandu','','nana']

for name in names:
    if name=='':
     pass #do nothing when the statment matches and continue with the loop in future can introduce the code what it can do.
    print (f"Names from list are {name}")

for name in names:
    if name=='':
     name=name.replace('',"unknown")
    print (f"Names from list are {name}")    