rule="lower" #global variable

def clean_name(name): #parameter
    cleaned =name.strip()
    print("clean:",cleaned)    #local variable  
    if rule=="lower":
        cleaned=cleaned.lower()
        print("clean:",cleaned)
        
clean_name("_jgyfhdhzWTNH")