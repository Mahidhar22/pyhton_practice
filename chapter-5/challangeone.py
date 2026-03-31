email_add="jhaml@gmail.com"
email_add=email_add.strip()
if email_add =="":
    print("email empty")

elif not("." in email_add and "@" in email_add) :
    print("Not Valid eml")
elif email_add.count('@')!=1:
    print ("many @ present in email")
elif not (email_add.endswith(".com") or email_add.endswith(".net") or email_add.endswith(".org")):
       print ("in valid domain")

elif len(email_add)>254:
    Print("long email") 
elif not(email_add[0].isalnum() and email_add[-1].isalnum()): 
    print("invalid email")   
else:
    print ("Email is valid")   


