person=['Mahi',29,'Threat Researcher','India']

name, _, role, _=person #skip some items when _ is given 

print(name)
print(role)

username,*_,origin=person #it will drop all value in the middle
print(username)
print(origin)

*_,area=person
print(area)