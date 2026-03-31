user={"id": 1,"age": 30,"city": "berlin"}

#accessing the value
print(user["id"]) #if key is not there then code will break
print(user.get("age")) #it will not break when key is not there return a None 
print(user.get("name","No key found")) #return with key not found message

#check for any key
print("age" in user)
print("name" not in user)
#view value or key from the dict
print(user.keys()) #for keys alone
print(user.values()) #for values alone
print(user.items())#for both key,value pairs

#looping 
for u in user:
    print(u,user[u])

for key, value in user.items():
    print(key,value)   

#add , Remove ,Update
user["name"]="john" #add can used when key is new
user["age"] =90 #update can be done like add but here is already present in the dict
user.update({"age":40,"city":"paris"}) #updating multiple value in one go
print(user)   

age=user.pop("age")#can break the code if the key is not there 
age=user.pop("caount","not found")#cant break the code if the key is not there it will shown message 
print(user)
print(age)

user.popitem()#remove last value from dict
print(user)

#creation
users ={
    "id":None,
    "name":None,
    "age":None
} #one way of creating a dict
print(users)
users=dict.fromkeys(["id","name","age"],None) #2nd way of cretaing a empty dict