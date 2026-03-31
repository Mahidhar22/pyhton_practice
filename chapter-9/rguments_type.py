rule="lower" #global variable

def clean_name(frst,last): #parameter
    f_name =frst.strip()
    l_name=last.strip()
    cleaned= f_name+l_name
      #local variable  
    if rule=="lower":
          cleaned= cleaned.lower()
          print("clean:",cleaned)
        
 #posotional Arguments manually we need to postion the file parameters if miss placed everythin   
clean_name("_jgyfhdhzWTNH","kjabfaADFEG")

#keyword argument we can use name of parameter to pass to function 
clean_name(frst="AsMSAA",last="MPASD")

#mixed argument but has one rule first should not be keyword argument
clean_name("madfEF",last="KJHFIUE")

#default parametry
def origin_name(frst,last,country="n/a"):
     f_name =frst.strip()
     l_name=last.strip()
     cleaned= f_name+l_name
      #local variable  
     if rule=="lower":
          cleaned= cleaned.lower()
          print("clean:",cleaned, "from",country)
   
   
origin_name(frst="AsMSAA",last="MPASD")
origin_name(frst="AsMSAA",last="MPASD",country="IND") #always keep the default para at the end cant mix them