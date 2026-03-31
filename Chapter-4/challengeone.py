user_name="mahidhar@gmail.com"
age=35
print(user_name!="" and age>=18)
password="mhabsjdbui"
print(len(password)>=8 and " " not in password)
print(user_name !="" and "@" in user_name and ".com" in user_name)
print(type(user_name)==str and user_name!= None and len(user_name)>5)
user_type="admin"
is_banned=True
Verified_email=True
print((user_type =="admin" or user_type=="moderator" ) and (is_banned or Verified_email))
