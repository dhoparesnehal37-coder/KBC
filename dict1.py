dict1={
    "name":"pranv",
    "age":20,
    "branch":"co"

}
print(dict1.keys())
print(dict1.values())
print(dict1.items())
print("branch=",dict1.get("branch"))
print(dict1.update({"ciy":"pune"}))
dict1.pop("age")
print(dict1)