password="ADSFDGHmNBV"
emial_ad="ajbfbnom@gmail.com"

if  password=="":
    print("empty password")
elif not (len(password)>8) :
    print ("Non standard password")
elif  not any(char.islower() for char in password):
        print ("atleast one char need to be lower order alphabet ") 
elif  not any(char.isupper() for char in password):
        print ("atleast one char need to be upper order alphabet ")            
elif password == emial_ad:
    print("email and password cant be same")  

elif (" " in password): 
    print("space in passwrod are not allowed") 
elif not(password[0].isalnum() and password[-1].isalnum()): 
    print("invalid ")
else:
    print("valid")  
