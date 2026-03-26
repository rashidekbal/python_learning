
userDetails={
    "name":"rashid",
    "age":21
}
users={"user1":{
    "name":"rashid"
},"user2":{
    "name":"raju"
}}
cubNums={x:x**3 for x in range(1,98)}
print(userDetails["name"])
print(users["user2"]["name"])
print(cubNums)

listofKeys=["x","y","z"]
new_dict=dict.fromkeys(listofKeys,55)
print(new_dict)