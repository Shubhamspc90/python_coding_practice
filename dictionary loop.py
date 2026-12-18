student = {
    "name":"shubham",
    "age":24,
    "PI":3.14
}

# A. Sirf Keys print karna
for i in student:
    print(i)
    
# B. Sirf Values print karna
for i in student.values():
    print(i)
    
# C. Keys aur Values dono print karna

for key,value in student.items():
    print(key," ",value)
    
    
    
# D. While loop 
student = {
    "name": "Shubham",
    "age": 24,
    "course": "MCA"
}

keys = list(student.keys())

i = 0
while i < len(keys):
    print(keys[i], ":", student[keys[i]])
    i += 1