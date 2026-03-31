person=['Mahi',29,'Threat Researcher','India']

name,age,job_role,country=person
print(name) #we can assign all the values of a list to normal single variable but ordered is important

#we need only one or two value from a list rest we can combine into a singel varible and get the detail
#using *details or asterrisk variable

name, *details ,county=person
print(details)
#only one first rest is detials

name,*data =person
print(data)

#only last important rest is details

*info,origin=person
print(info)
#only one * allowed one time 

#rule of unpacking variable should match to that no of object in list and vicevarsa
#if there is mismatch we can use * in the new decalred variable name,*details =person
numbers=[1]
first, *rest=numbers #only works when has less content in list then varible declared using *

print(first)
print (rest)
