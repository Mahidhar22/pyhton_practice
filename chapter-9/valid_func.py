#Task : perform validation if password is minimum length of 8 char
def is_valid_password(password):
    return len(password)>=8

print(is_valid_password("123435"))
print(is_valid_password("213543647586"))
