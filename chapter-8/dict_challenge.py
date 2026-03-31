user={"id": 1,"age": 30,"city": "berlin","name":"alkhgkt"}

sorted_user={
    k:v.upper()
    for k,v in user.items()
    if isinstance(v,str)
}
print(sorted_user)

