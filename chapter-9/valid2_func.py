#Task:check if email has basic valid format

def is_valid_email(email):
   return "@" in email and "." in email

print(
is_valid_email("Sarakja@gmail.com"))

print(
is_valid_email("Sarakja@gmailcom"))