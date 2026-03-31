#Action function it is logging the data in to a log files
def write_log(message):
    with open(r"C:\Users\lokesh\Desktop\Mahidhar_py_pract\chapter-9\app.log","a") as file:
        file.write(message+"\n")
#validation function which check format if email
def is_valid_email(email):
   return "@" in email and "." in email

#transformation function where it will take a email and change the data into what required

def clean_and_split(email):
    clean_email=email.strip().lower()
    username,domain=clean_email.split("@")
    return {"user Name":username,"domain":domain}

#orchistator function will organise everything in order as per the requirmene
def orchirasto_for_email(email):
    write_log("APP started")
    if not is_valid_email(email):
        write_log(f"inavalid Email Entered:{email}")
    else:   
        clean_email=clean_and_split(email)
        write_log(f"Email Entered:{clean_email}")
    write_log("APP Ended")

#Main of the code 
email=input("please enter the email:")
orchirasto_for_email(email)