student={
    "name":"Abhi",
    "age":24,
    "address":"Palakkad"
}
print(student)
# print(type(student))
student["usn"]=1202
print(student)
student["age"]=20
print(student)
emp={
    "name ":"Udayi",
    "age":91,
    "address":"Africa"
}
print(emp)
for i in emp:
    print(i)
for i in emp:
    print(emp[i])
for i in emp.values():
    print(i)
for i in emp.keys():
    print(i)
for i in emp.items():
    print(i)