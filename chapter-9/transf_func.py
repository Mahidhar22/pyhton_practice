#Task:clean an email and split it into username and domain.
def clean_and_split(email):
    clean_email=email.strip().lower()
    username,domain=clean_email.split("@")
    return {"user Name":username,"domain":domain}

print(clean_and_split("Majhds@gmail.com"))

